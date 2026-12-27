# Prüfprotokoll · Vom Grundriss zur Kostenzeile

> **Ausgangsstand vor der Umsetzung.** Die ursprünglichen Befunde bleiben hier zum Vergleich erhalten. [Aktueller Stand mit Tests und Grenzen](UMSETZUNG.md) · [Berechnete Urkalkulationen](URKALKULATION.md)

22. Dezember 2026 · [Entwicklungsfahrplan](ENTWICKLUNGSFAHRPLAN.md) · [Systemanalyse](SYSTEMANALYSE.md)

## Was geprüft wurde

Arbeitskopie von `vectoplan-server` mit 18 Dienstverzeichnissen, einschließlich laufender lokaler Änderungen. Docker zeigte zum Prüfzeitpunkt keine laufenden Container des CAD- und Fachstapels. Die folgenden Prüfungen liefen mit Python 3.12 und Node 18.20.7 in lokalen Testumgebungen. Sie greifen auf Testdaten oder die ausgelieferten Kataloge zu. Keine Aussage über die Zahl der Produkte oder die kundenspezifischen Kalkulationen in einer produktiven Datenbank. Keine Browserabnahme, Lastmessung, Prüfung eines realen Gebäudes oder fachliche Freigabe.

**Grundlage der Stichprobe** · Server `363116b`, Library `827d9f9`, Core `9c37970`, Automatic Plan `cb426da`, CAD `13614f0`, Chunk `0fbc225`, App `fc0c7e5`, LV `2ec96fd`, Statik `6c7046e`, Energie `775c4d2`, Schall `864b8a3`, QS `80b1e3b`. Die Kennungen bezeichnen die jeweiligen HEADs. Insbesondere CAD und mehrere Fachmodule enthielten zusätzliche Änderungen. Die Kennungen allein stellen diesen Stand daher nicht vollständig wieder her.

## Bestandstests

Auswahl je Dienst, ohne doppelte Zählung wiederholter Läufe. In Summe **286 bestandene Python-Tests, zwei fehlgeschlagene Python-Tests und 32 bestandene Node-Tests**. Die Skripte unten werden separat gezählt.

| Arbeitsverzeichnis | Python-Auswahl unter `tests/`, jeweils `test_<Name>.py` | Ergebnis |
|---|---|---|
| Server | planning_contract, project_files_catalog | 2 bestanden |
| App | planning | 17 bestanden |
| Automatic Plan | junctions, solids | 8 bestanden |
| Core | quantities | 11 bestanden |
| Library | acoustic_catalog, material_catalog, work_catalog, create_library_source_and_manufacturer_products, hatch_patterns_and_standard_library, parametric_geometry_contract | 39 bestanden, 2 fehlgeschlagen |
| LV | model_quantities, material_demand, costing_api, construction_costs, calculation_api | 27 bestanden |
| Statik | planning, wall_variants, shell_and_sections, structure_references, roof_frame, cad_loads, building | 64 bestanden |
| Energie | thermal, planning, assemblies, native_balance | 48 bestanden |
| Schall | alle Python-Tests im Testverzeichnis | 70 bestanden |
| CAD | Node mit `planning_host`, `planning_wall_material`, `studio_mass`, `studio_draft`, jeweils `.test.cjs` | 32 bestanden |

Die zwei Fehler liegen in [derselben Testdatei](tests/test_create_library_source_and_manufacturer_products.py). Der Oberflächentest erwartet die feste Assetversion `20260815.1`, das [Template](templates/vplib/create.html) verwendet `20260825.plan-representation.2`. Den Test auf Reihenfolge, Laden und Wirkung der Module umstellen. Der Rollentest importiert `platform_private.manufacturer_registry_service`. Das Modul fehlt in dieser Arbeitskopie und ist laut [Git-Konfiguration](.gitignore) vom öffentlichen Dienst ausgenommen. Den öffentlichen Schnittstellenvertrag mit einem Testanbieter prüfen und die reale Rollenprüfung zusätzlich im privaten Build ausführen. Die Wirksamkeit der produktiven Rechte ist hier offen.

| Prüfung aus `vectoplan-server` | Ergebnis und Reichweite |
|---|---|
| `python scripts/test_model_quantities.py` | Bestanden. Synthetischer CAD-Befehl, Chunk-Aufbereitung mit Testantwort, Core, Preisbuch, LV, X83/X84 und sechs PDF-Varianten. Dieser Test übergibt `initial=True` ohne `routing`. |
| `python scripts/test_qs.py` | Bestanden. LV → QS → Filecloud mit Projektabgrenzung, Wiederholung und Versionsverlauf. |
| `python scripts/test_project_files.py` | Bestanden. Übergabe von 13 Dokumentarten einschließlich Modell, Kalkulation und Abrechnung. |
| `python scripts/sync_planning.py --check` · `python scripts/sync_project_files.py --check` | Beide bestanden. Diese Prüfungen decken den separaten Abgleich der Grundrissdateien nicht ab. |
| `python services/vectoplan-automatic-plan/tools/sync_clients.py --check` | **Abweichung** bei `vectoplan-cad/static/cad/automatic_plan.js`. Nur diese eine der 14 verglichenen Spiegeldateien wich nach Normalisierung der Zeilenenden ab. Die CAD-Kopie enthält zusätzlich `contactSpans` und `openingAudit`. |
| Im Library-Verzeichnis `python scripts/build_standard_library_v1.py --check` | 55 Familien und 362 Varianten validiert. Separat wurden alle 55 `commercial/pricing.json` und `manufacturer/contract.json` ausgewertet. 362 Preisregeln, 0 vollständig, 55 generische Herstellerverträge. |

## Eigene Vergleichsläufe

Die folgenden Fälle verwenden die tatsächlichen Adapter und Berechnungsfunktionen. Der Test erzeugt eine gültig geformte Aufbaukennung im Speicher. Zur Prüfung der Zuordnung ruft er `route()` ohne vorhandene Projektpositionen auf. Es werden weder ein Preis gespeichert noch ein Angebot oder ein Prüfbericht erzeugt. Die Testzahlen beschreiben ausschließlich den analysierten Stand.

| Fall | Eingabe | Beobachtung | Erwartung nach Korrektur |
|---|---|---|---|
| A · Produkt | 10 × 3 m, 365 mm, `schlagmann_s9_365` | CAD bindet S9. Core meldet 30 m² ohne Material und Aufbau. Das Hochbaumuster schlägt `06.010` mit 116,88 €/m² vor. Null Rezeptzeilen. | S9 mit Aufbaustand bis zum Rezept. Ohne freigegebenen Satz bleibt die Kalkulation offen. |
| B · Baustoffwechsel | Gleiche Abmessungen, `timber` | Derselbe Mengenzeilen-Hash und derselbe T8-Musterpreis wie in A. | Gleiche Fläche, anderes Materialprofil, kein T8. Geänderte Modellrevision und fachliche Änderung am Bauteil unterscheiden. |
| C · Teilhöhe | Wandhöhe 2,40 m, Geschosshöhe 3 m | CAD liest 2,40 m, Core 3 m. 30 statt 24 m², Differenz 6 m² oder 25 % des Solls. | 24 m², 8,76 m³. Öffnungen auch bei Höhenversatz korrekt beschneiden. |
| D · Rollen | 6 × 3 m, `inner=150`, keine explizite `manualWidth` | Wohnungstrennwand, Treppenraum und Schacht ergeben in CAD 240, 175 und 200 mm. Core liefert dreimal 150 mm und 2,70 m³. | 4,32 / 3,15 / 3,60 m³. Der aktuelle Generator schreibt für einige Rollen schon `manualWidth`. Der Fall betrifft fehlende Einzelvorgaben. |
| E · Volumenkörper | Stahl als Bauweise, Skelett, 10 × 6 m, Raster 5 m, keine Öffnungen | Zwei Stützen im generierten Geschoss. Planungsadapter meldet `unsupported`. Core liefert 0 Beiträge und 0 Hinweise. | Sichtbarer Hinweis auf nicht erfasste Bauteile. Später separate, referenzierbare Stäbe, Platten und Anschlüsse. |
| F · Preisgültigkeit | 16 St/m² × 5 €/St, ausschließlich die Leistung ist seit 31.12.2020 abgelaufen, Musterpreise aus | Direktzuordnung meldet ungültigen Preisstand. Über `routing=True` entsteht ein Vorschlag von 80,0000 €/m² ohne Hinweis. | Beide Wege melden abgelaufen, Menge bleibt verfügbar. Separat Ablauf der Einzelzeile und explizite Null testen. |

### G · Vom Generator zu vier Fachmodulen

Der letzte Geometriefall verwendet die erste Variante des [vorhandenen 19 × 11-m-Testfalls](../vectoplan-automatic-plan/tests/test_junctions.py) als einzelnes Geschoss. Seine sieben tragenden Außenwände erhalten denselben S9-Aufbau. Die Aufrufe testen die Datenübergabe und einzelne Rechenschritte. Die Fachgrenzen sind dabei entscheidend.

| Stufe | Ergebnis |
|---|---|
| CAD und Schall | CAD ordnet den Aufbau sieben Außenwänden zu. Der serverseitige Schallauszug erkennt 36 Wände, davon sieben mit der Bindung. Das ist noch keine Schallprognose. |
| Statik | `initialise` übernimmt für `wall2` bei CAD-Lasten und automatischer Ziegelauswahl 10 kN/m³ und fₖ = 6,8 N/mm². E = 7.480 N/mm² ist im Code geschätzt. `wall0` wird wegen einer Tür 37,5 mm außerhalb der Kontaktachse zurückgewiesen. |
| Energie | `collectAssemblies` und `assemblyU` erhalten für `wall2` eine Schicht von 365 mm mit λ = 0,09 W/(m·K). Daraus folgen im Adapter rund 0,237 W/(m²·K). Das ist die Modellschicht ohne Putz. Ein Vergleich mit einem Hersteller-U-Wert setzt gleiche Randbedingungen und gleiche Schichten voraus. |
| Core und LV | 109 Beiträge, 36 Wände, keine Core-Hinweise. Die sieben Außenwände ergeben gruppiert 130,894 m². Bei aktivierten Musterpreisen erscheint `06.010` mit 116,88 €/m², ohne Produktrezept. Die geometrische Menge und die statische Verwendbarkeit brauchen eigene Status. |

### Vergleichsläufe wiederholen

Der folgende Python-Block läuft aus `vectoplan-server`. Er benötigt Node und die Python-Abhängigkeiten der beteiligten Dienste. Falls getrennte Umgebungen verwendet werden, kann je Dienst der Interpreter über `PY_AUTOMATIC_PLAN`, `PY_STATIK`, `PY_LIBRARY`, `PY_CORE` oder `PY_LV` gewählt werden. Das Skript setzt für den CAD-Test die kameraunabhängige Koordinatentransformation auf Identität, die Basishöhe auf null und nutzt keine freien 2D-Konturen. Es prüft die isolierten Funktionen, ohne einen Server zu starten. Die Ausgabe soll sich nach der Korrektur ändern.

```python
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
        cmd, cwd=Path("services") / ("vectoplan-" + service),
        input=json.dumps(payload), text=True, encoding="utf-8",
        capture_output=True, timeout=90,
    )
    if result.returncode:
        raise RuntimeError(service + "\n" + result.stderr)
    return json.loads(result.stdout.splitlines()[-1])


lib = run("library", """
import json
from src.library.services.assemblies import resolve
from routes.work_catalog import seed, variants, lv_targets, UNITS
a = resolve(dict(name="S9", role="exterior", bearing=True, family="masonry",
    width=365, system="schlagmann_s9_365", layers=[dict(name="S9", role="core", mm=365)]))
a.update(id="a"*32, version=1)
book = dict(works=seed(), variants=variants(), lvTargets=lv_targets(), units=UNITS)
print(json.dumps(dict(assembly=a, book=book)))
""")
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
const plan = mode==='plan' ? generated : {
  options:{wall:365,inner:150,slab:200,rise:3000,construction:mode==='Holz'?'timber':'masonry'},
  rooms:[],units:[],cores:[],doors:[],windows:[],outline:{points,holes:[]},
  walls:[{a:points[0],b:points[1],outside:true,bearing:true}]
};
if(mode==='kurz')plan.walls[0].height=2400;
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
for mode in ("S9", "Holz", "kurz", "party", "stair", "shaft", "Volumen", "plan"):
    cad = run("cad", cad_code, dict(a=lib["assembly"], mode=mode, generated=generated), node=True)
    elements = cad["elements"]
    e = next((v for v in elements if v["kind"]=="wall"), elements[0])
    core = run("core", core_code, cad["model"])
    print(mode, "CAD", e["kind"], e.get("material"), e.get("thickness"), e.get("height"),
          e.get("assembly"), "Stützen", cad.get("columns"))
    print("Core", core["total"], "Beiträge", len(core["rows"]), "Wände", core["issues"][:1])
    if not core["rows"]:
        continue
    print("Erste Wand", core["rows"][0])
    if mode == "plan":
        sound = run("schall", "require('./src/extract.cjs')", cad["model"], node=True)
        walls = sound["floors"][0]["walls"]
        print("Schall", len(walls), "Wände,", sum(bool(w.get("library")) for w in walls), "gebunden")
        samples = [v for v in elements if v.get("assembly")]
        good = next(v for v in samples if not v.get("openingProblems"))
        bad = next((v for v in samples if v.get("openingProblems")), None)
        print("Statik", run("statik", """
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
""", [good, bad]))
        print("Energie", run("energie", """
import fs from 'node:fs';
import {collectAssemblies, assemblyU} from './frontend/energy-assemblies.js';
const e=JSON.parse(fs.readFileSync(0,'utf8'));
const r=collectAssemblies([e],new Map(),'test',{materials:[]}).snapshot.parts[0];
console.log(JSON.stringify([e.part,r.source,assemblyU(r),r.layers.map(l=>[l.mm,l.lambda])]));
""", good, node=True))
        core["rows"] = [r for r in core["rows"] if r["side"]=="outside"]
    print("LV", run("lv", lv_code, dict(book=lib["book"], model=core,
          prices=True, settings=dict(routing=True, initial=False))))

work = dict(role="wall", id="old", measure="area", name="Versuch", variant="v", uid="p",
            lvTarget="06", until="2020-12-31", date="2020-01-01", phase="new",
            lines=[dict(component_type="material", id="a", description="Test", unit="St",
                        quantity_per_unit="16", unit_cost="5", basis="area")])
row = dict(role="wall", id="id", side="outside", area=1, thickness=.365, hash="1",
           library=dict(variantId="v", vplibUid="p", revisionHash="v1"))
for settings in ({}, {"routing": True}):
    print("Ablauf", settings, run("lv", lv_code, dict(book=dict(works=[work], units={"area":"m²"}),
          model=dict(rows=[row], issues=[]), settings=settings, prices=False)))
```
