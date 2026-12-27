"""Synthetic SQLite catalog and in-process LV measurements. No network or real projects."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import tracemalloc

LIB = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(LIB))

from flask import Flask
from extensions import db
from models import import_all_models
from models.manufacturer_registry import ManufacturerOrganization as Manufacturer
from models.creative_library import CreativeLibraryProductVariant as Product
from routes.work_catalog import estimate_works, work_catalog, UNITS


def benchmark(fn, repeats=20):
    fn()
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        data = fn()
        samples.append(time.perf_counter()-start)
    tracemalloc.start()
    fn()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return dict(p95ms=round(1000*sorted(samples)[-2],2),bytes=len(data),pythonPeakKiB=peak//1024)


def main():
    import_all_models()
    app=Flask(__name__)
    app.config.update(TESTING=True,SQLALCHEMY_DATABASE_URI="sqlite://")
    db.init_app(app)
    app.register_blueprint(work_catalog)
    os.environ["VECTOPLAN_MODEL_KEY"]="benchmark"
    with app.app_context():
        Manufacturer.__table__.create(db.engine)
        Product.__table__.create(db.engine)
        db.session.add(Manufacturer(id=1,uid="m1",organization_key="werk",name="Werk",owner_subject="test"))
        db.session.commit()
    client=app.test_client()
    def search():
        result=client.get("/api/v1/material-products?q=Stein&offset=100",
                          headers={"X-Service-API-Key":"benchmark"})
        assert result.status_code==200 and len(result.json["items"])==100
        return result.data
    begin=0
    for count in (1000,10000,100000):
        with app.app_context():
            for n in range(begin,count,1000):
                db.session.execute(Product.__table__.insert(),[
                    dict(id=i+1,uid=f"test{i}",manufacturer_org_id="m1",family_db_id=1,
                         product_name=f"Stein {i:06}",sku=str(i),status="approved",visible=True)
                    for i in range(n,n+1000)])
            db.session.commit()
        print("Artikel", count, benchmark(search), flush=True)
        begin=count
    work=next(w for w in estimate_works() if w["systemId"]=="schlagmann_s9_365")
    import inspect
    subprocess.run([sys.executable,"-B","-X","utf8","-c",inspect.getsource(benchmark)+MODEL],
                   input=json.dumps(dict(works=[work], units=UNITS)), text=True,encoding="utf-8",
                   cwd=LIB.parent/"vectoplan-lv", check=True)


MODEL = """
import json,sys,time,tracemalloc
from src.library.quantities import group_rows
book=json.load(sys.stdin)
work=book["works"][0]
wall=dict(role="wall",material="masonry",side="outside",wallRole="exterior",bearing=True,
          floor="EG",thickness=.365,hash="h",assemblyId="a"*32,assemblyVersion=1,area=10,count=1)
wall.update({k: work[k] for k in ("productUid","productRevision","designRevision","systemId")})
def measure():
    groups,issues=group_rows(model,book,{})
    assert not issues and len(groups)==1
    assert next(iter(groups.values()))["quantity"]==str(count*10)+".000"
    return json.dumps(groups).encode()
for count in (100,1000,10000):
    model=dict(rows=[dict(wall,id=str(i)) for i in range(count)],issues=[])
    print("Wände",count,benchmark(measure))
"""


if __name__=="__main__":
    main()
