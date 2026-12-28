"""Cross-process regression for wall geometry, disciplines and cost routing. No DB."""
import json
import os
import subprocess
import sys
from pathlib import Path


def run(service, code, payload=None, *, node=False):
    if node:
        flags = ["--experimental-default-type=module"] if service == "energie" else []
        cmd = ["node", *flags, "-e", code]
    else:
        python = os.getenv("PY_" + service.upper().replace("-", "_"), sys.executable)
        cmd = [python, "-B", "-X", "utf8", "-c", code]
    result = subprocess.run(
        cmd, cwd=Path(__file__).resolve().parents[2] / ("vectoplan-" + service),
        input=json.dumps(payload), text=True, encoding="utf-8",
        capture_output=True, timeout=90,
    )
    if result.returncode:
        raise RuntimeError(service + "\n" + result.stderr)
    return json.loads(result.stdout.splitlines()[-1])


library_code = """
import json
from src.library.services.assemblies import resolve
from routes.work_catalog import seed, variants, lv_targets, UNITS
a = resolve(dict(name="S9", role="exterior", bearing=True, family="masonry",
    width=365, system="schlagmann_s9_365", layers=[dict(name="S9", role="core", mm=365)]))
a.update(id="a"*32, version=1)
book = dict(works=seed(), variants=variants(), lvTargets=lv_targets(), units=UNITS)
print(json.dumps(dict(assembly=a, book=book)))
"""
lib=run("library",library_code)
generated = run("automatic-plan", """
import json
from src.planner import plan
variants = plan(dict(schema="vp-plan/1",
    ring=[[0,0],[19000,0],[19000,11000],[0,11000]], path=[[0,5500],[19000,5500]],
    options=dict(count=10, depth=11000, lifts=1, window=1271)))
print(json.dumps(variants[0]))
""")
cad_code = """
globalThis.window = globalThis;
globalThis.polygonClipping = require('./static/cad/vendor/polygon-clipping-0.15.7.umd.min.js');
require('./static/cad/js/studio_floor.js');
require('./static/cad/drafting.js');
require('./static/cad/automatic_plan.js');
require('./static/cad/js/assembly-bindings.js');
require('./static/cad/js/planning_geometry.js');
const {a,mode,generated} = JSON.parse(require('node:fs').readFileSync(0,'utf8'));
const points = [[0,0],[10000,0],[10000,6000],[0,6000]];
let plan = mode==='plan' ? generated : {
  options:{wall:365,inner:150,slab:200,rise:3000,construction:mode==='Holz'?'timber':'masonry'},
  rooms:[],units:[],cores:[],doors:[],windows:[],outline:{points,holes:[]},
  walls:[{a:points[0],b:points[1],outside:true,bearing:true}]
};
if(mode==='kurz')plan.walls[0].height=2400;
if(mode==='Einzel'){
  const item={kind:"wall",level:0,part:"wall0"};
  plan=VPAssemblies.assignWall(plan,item,a);
  plan.walls.unshift({a:points[2],b:points[3],outside:true,bearing:true});
  if(VPAssemblies.resolve(plan,a,item)||!VPAssemblies.resolve(plan,a,{...item,part:"wall1"}))
    throw Error("Falsche Zuordnung nach Umordnung");
}
if(['party','stair','shaft'].includes(mode))
  Object.assign(plan.walls[0],{outside:false,wallKind:mode,a:[2000,2000],b:[8000,2000]});
if(mode==='S9'||mode==='plan')plan.assemblyBindings={[VPAssemblies.key(a)]:a};
const body={role:'building',storeys:{count:1,rise:3000,levelIds:['eg']},
  free_points_mm:plan.outline.points,automatic:plan};
let columns;
if(mode==='Volumen'){
  delete body.automatic;
  body.mass={construction:'steel',skeleton:true,grid:5000,wall:365,
    usage:'industrial',edge:'outside',interior:true};
  const M=require('./static/cad/js/studio_mesh.js');
  require('./static/cad/mass_plan.js');
  body.mesh_mm=M.fromLevels([0,3000].map(y=>points.map(([x,z])=>[x,y,z])));
  columns=VPMass.generate(M,body.mesh_mm,body.storeys,body.mass)[0].columns.length;
}
globalThis.CadStudioGeometry={dimensions:()=>({base:0}),contours:()=>[]};
const elements=CadPlanningGeometry({
  items:()=>[{metadata:{...body,storey_id:'eg'},primitive_ref:'b'}],
  source:()=>'b',label:()=>'Test',state:{building:{storeys:[{id:'eg',elevationMm:0}]}},
  api:{toPlan:p=>p,transform:p=>p}
});
console.log(JSON.stringify({model:{bodies:[{id:'b',body}]},columns,elements}));
"""
core_code = """
import json, sys
from src.construction.quantities import measure
rows, issues = measure(json.load(sys.stdin), [])
print(json.dumps(dict(rows=[w for w in rows if w["role"]=="wall"],
                      total=len(rows), issues=issues)))
"""
lv_code = """
import json, sys
from types import SimpleNamespace
from src.library.routing import route
x = json.load(sys.stdin)
doc = SimpleNamespace(setup=dict(template="hochbau-neubau", prices=x["prices"]))
groups, issues, _ = route(x["model"], x["book"], x["settings"], doc, [], {})
print(json.dumps(dict(groups=[dict(sample=q["work"].get("sample"),
    defaultEP=q["work"].get("defaultEP"), proposal=q["proposal"],
    lines=len(q["lines"]), quantity=q["quantity"]) for q in groups.values()], issues=issues)))
"""
for mode in ("S9", "Holz", "kurz", "Einzel", "party", "stair", "shaft", "Volumen", "plan", "Dryfix"):
    dry=mode=="Dryfix"
    if dry:
        lib=run("library",library_code.replace("schlagmann_s9_365","schlagmann_s9_dryfix_365"))
        mode="plan"
    cad = run("cad", cad_code, dict(a=lib["assembly"], mode=mode, generated=generated), node=True)
    elements = cad["elements"]
    e = next((v for v in elements if v["kind"]=="wall"), elements[0])
    core = run("core", core_code, cad["model"])
    print(mode, "CAD", e["kind"], e.get("material"), e.get("thickness"), e.get("height"),
          e.get("assembly"), "Stützen", cad.get("columns"))
    print("Core", core["total"], "Beiträge", len(core["rows"]), "Wände", core["issues"][:1])
    if not core["rows"]:
        assert mode=="Volumen" and cad.get("columns") and core["issues"]
        continue
    if mode!="plan":
        assert core["rows"][0]["thickness"]*1000 == e["thickness"]
    if mode=="Einzel":
        assert "assembly" not in e
        assert not core["rows"][0].get("systemId") and core["rows"][1]["systemId"]==lib["assembly"]["system"]
        assert "/@" in core["rows"][1]["elementId"]
        assert next(v for v in elements if v["part"]=="wall1")["assembly"]["system"]==lib["assembly"]["system"]
        core["rows"]=core["rows"][1:]
    if mode == "plan":
        sound = run("schall", "require('./src/extract.cjs')", cad["model"], node=True)
        walls = sound["floors"][0]["walls"]
        print("Schall", len(walls), "Wände,", sum(bool(w.get("library")) for w in walls), "gebunden")
        samples = [v for v in elements if v.get("assembly")]
        good = next(v for v in samples if not v.get("openingProblems"))
        bad = next((v for v in samples if v.get("openingProblems")), None)
        assert len(samples)==7 and sum(bool(w.get("library")) for w in walls)==7
        statics=run("statik", """
import json, sys
from src.projects.building import initialise, DEFAULTS, Unsupported
result = {}
for raw in json.load(sys.stdin):
    if not raw:
        continue
    try:
        p = initialise(raw, dict(DEFAULTS, rdk="auto", loadMode="cad"), {})
        result[raw["part"]] = [p.get("E"), p.get("density"), p.get("brick")]
    except Unsupported as exc:
        result[raw["part"]] = str(exc)
print(json.dumps(result))
""", [good, bad])
        assert bad and "37,5 mm" in statics[bad["part"]]
        brick=statics[good["part"]][2]
        assert brick["productRevision"]==lib["assembly"]["productRevision"]==good["assembly"]["productRevision"]
        assert brick["fk"]==(5.3 if dry else 6.8)
        assert brick["gammaM"]==(1.8 if dry else 1.5)
        assert statics[good["part"]][1]==(8.5 if dry else 10)
        energy=run("energie", """
import fs from 'node:fs';
import {collectAssemblies, assemblyU} from './frontend/energy-assemblies.js';
const e=JSON.parse(fs.readFileSync(0,'utf8'));
const r=collectAssemblies([e],new Map(),'test',{materials:[]}).snapshot.parts[0];
console.log(JSON.stringify([e.part,r.source,assemblyU(r),r.layers.map(l=>[l.mm,l.lambda])]));
""", good, node=True)
        assert energy[-1]==[[365, .09]] and brick["productRevision"] in energy[1]
        core["rows"] = [r for r in core["rows"] if r["side"]=="outside"]
    result=run("lv", lv_code, dict(book=lib["book"], model=core,
          prices=True, settings=dict(routing=True, initial=False)))
    assert len(result["groups"])==1
    group=result["groups"][0]
    assert group["defaultEP"] is None and not group["sample"]
    if mode in ("plan","S9","Einzel"):
        assert group["proposal"]==("172.1230" if dry else "171.9544") and group["lines"]==3
        assert group["quantity"]==("130.894" if mode=="plan" else "30.000")
    else:
        assert group["proposal"] is None and group["lines"]==0
    if mode=="kurz":
        assert group["quantity"]=="24.000"
    print("LV",group)

work = dict(role="wall", id="old", measure="area", name="Versuch", variant="v", uid="p",
            lvTarget="06", until="2020-12-31", date="2020-01-01", phase="new",
            lines=[dict(component_type="material", id="a", description="Test", unit="St",
                        quantity_per_unit="16", unit_cost="5", basis="area")])
row = dict(role="wall", id="id", side="outside", area=1, thickness=.365, hash="1",
           library=dict(variantId="v", vplibUid="p", revisionHash="v1"))
for settings in ({}, {"routing": True}):
    expired=run("lv", lv_code, dict(book=dict(works=[work], units={"area":"m²"}),
          model=dict(rows=[row], issues=[]), settings=settings, prices=False))
    assert expired["groups"][0]["proposal"] is None and expired["issues"]
print("Wandübernahme und Gültigkeit bestätigt.")
