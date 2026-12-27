"""Exercise the real Library and LV over loopback. Never writes project data."""
import os
import runpy
import sys
from pathlib import Path

SERVER = Path(__file__).resolve().parents[3]
tools = runpy.run_path(str(SERVER / "scripts/test_model_quantities.py"))
env = dict(os.environ, VECTOPLAN_MODEL_KEY="test-model", VECTOPLAN_MODEL_POLL_SECONDS="0",
           PYTHONDONTWRITEBYTECODE="1", NO_PROXY="127.0.0.1,localhost")

CHECK = '''
from src.lvs.service import get_lv_document
from src.items.service import list_items
from src.costing.materials import report
from src.library.link import sync
from src.library import model_client
from copy import deepcopy
from models.model_link import ModelLink
from decimal import Decimal
import json
offers = call(m+"estimates")
assert len(offers["items"]) == 128
assert len([p for p in offers["items"] if p["work"].get("sampleCode")]) == 113
by_id={p["work"]["systemId"]:p for p in offers["items"]}
s9=by_id["schlagmann_s9_365"]
assert s9["cost"]=="171.9544"
assert by_id["schlagmann_s9_dryfix_365"]["cost"]=="172.1230"
assert by_id["schlagmann_spz_240"]["lines"][2]["quantity_per_unit"]=="0.1200"
assert call(base+"/setup","POST",dict(name="Hochbau",template="hochbau-neubau",estimates=True,estimateEP=True,prices=False))
with app.app_context():
    rows=list_items("prj_model",base.split("/")[-1])
    positions=[i for i in rows if i.item_type=="position"]
    assert len(positions)==113
    assert all(i.cost_components and i.unit_price is not None for i in positions)
    t8=next(i for i in positions if "T8" in i.short_text and "36,5" in i.short_text)
    assert t8.unit_price!=Decimal("116.88")
    assert t8.cost_components[1].material_details["system_id"]=="schlagmann_t8_365"
    print("Hochbau",len(positions),"Positionen",sum(len(i.cost_components) for i in positions),"Kostenzeilen, T8",t8.unit_price)
    snapshot=report("prj_model",base.split("/")[-1])
    assert not any(s in json.dumps(snapshot,default=str) for s in ("unit_cost","rate_source","171.9544","priceStatus","notes"))
assert b"<UP>" not in call(base+"/exports/gaeb?phase=83")
other="/v1/lvs/"+call("/v1/lvs","POST",{"name":"Ohne Preis"})["public_id"]
call(other+"/setup","POST",dict(name="Ohne Preis",template="hochbau-neubau",estimates=True,prices=False))
with app.app_context():
    rows=list_items("prj_model",other.split("/")[-1])
    assert all(i.unit_price is None for i in rows)
    assert sum(bool(i.cost_components) for i in rows)==113
project="prj_model"
old=call("/v1/lvs","POST",{"name":"Muster"})["public_id"]
oldpath="/v1/lvs/"+old
call(oldpath+"/setup","POST",dict(name="Alt",template="hochbau-neubau",prices=True))
target=oldpath+"/model/estimate-supplement"
preview=call(target)
assert len(preview["items"])==113, len(preview["items"])
first=preview["items"][0]
call("/v1/items/"+first["item"],"PATCH",{"unit_price":"650","short_text":"Individuell"})
current=call(target)
assert len(current["items"])==112 and preview["token"]!=current["token"]
assert call(target,"PUT",dict(token=current["token"]))["count"]==112
assert not call(target)["items"]
with app.app_context():
    positions={i.public_id:i for i in list_items(project,old) if i.item_type=="position"}
    changed=positions[first["item"]]
    assert changed.unit_price==650 and not changed.cost_components
    for p in current["items"]:
        assert positions[p["item"]].unit_price==Decimal(str(p["current"]))
        assert positions[p["item"]].cost_components
print("Altbestand ergänzt, manuelle Position und 112 vorhandene EP erhalten")
lv=call("/v1/lvs","POST",{"name":"Modell"})["public_id"]
path="/v1/lvs/"+lv+"/model/"
work=s9["work"]
def fake_snapshot(project,tag=None):
    if tag=="r1":
        return None
    wall=dict(id="w",role="wall",material="masonry",side="outside",wallRole="exterior",bearing=True,
              floor="EG",thickness=.365,hash="h",assemblyId="a"*32,assemblyVersion=1,
              area=27,phase="new",count=1)
    wall.update({k: work[k] for k in ("productUid","productRevision","designRevision","systemId")})
    return dict(project=project,source={"world":"w"},complete=True,etag="r1",issues=[],rows=[wall])
model_client.snapshot=fake_snapshot
def apply(refresh=False):
    request=dict(settings=dict(routing=True,initial=False),refresh=refresh)
    before=call(path+"preview","POST",request)
    group=next(iter(before["groups"].values()))
    assert not before["blockers"] and group["proposal"]
    call(path+"apply","POST",dict(**request,token=before["token"]))
    return group
assert apply()["proposal"]=="171.9544"
with app.app_context():
    pos=next(i for i in list_items(project,lv) if i.item_type=="position")
    assert pos.quantity==27 and pos.unit_price is None and len(pos.cost_components)==3
    assert report(project,lv)["groups"][0]["total"]==Decimal("444.96")
    uid=pos.public_id
    lines=call("/v1/items/"+uid+"/cost-components")["components"]
    assert "8405" in lines[1]["notes"]
    lines[0]["unit_cost"]="55.00"
    call("/v1/items/"+uid,"PATCH",{"unit_price":"180","cost_components":lines})
work["lines"][1].update(unit_cost="7",rate_source="Testangebot",rate_note="")
res=call(m+"catalog","PUT",dict(work=work,revision=0))
assert res["revision"]==1
assert apply()["proposal"]=="171.9544"
after=apply(True)
assert after["proposal"]=="148.8000" and after["overrides"]
with app.app_context():
    pos=next(i for i in list_items(project,lv) if i.item_type=="position")
    assert pos.unit_price==180 and pos.cost_components[0].unit_cost==55 and pos.cost_components[1].unit_cost==7
    assert len(pos.cost_components)==3
print("S9, Dryfix, S-Pz, Revision, lokale Änderungen, QS und GAEB bestätigt")
'''


def run():
    with tools["run"]("app",tools["GRANT"],env=env) as p:
        out,_=p.communicate(timeout=60)
        assert p.returncode==0
        env["TEST_MODEL_GRANT"]=out.strip().splitlines()[-1]
    with tools["serve"]("library",tools["LIBRARY"],env) as endpoint:
        env["VECTOPLAN_LIBRARY_INTERNAL_URL"]=endpoint
        program=tools["LV"].split("catalog=call")[0]+CHECK
        with tools["run"]("lv",program,env=env) as p:
            out,_=p.communicate(timeout=120)
            print(out)
            assert p.returncode==0


if __name__ == "__main__":
    run()
