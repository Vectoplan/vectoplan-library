from copy import deepcopy
from decimal import Decimal
from types import SimpleNamespace
import importlib

import pytest
from extensions import db
from flask import Flask

from routes.work_catalog import estimate_works, work_catalog, WorkCatalogRevision
from src.library.services.assemblies import resolve
from src.library.services.estimates import direct_cost


def test_all_estimates_unique_complete_and_independent_of_company_ep():
    works = list(estimate_works())
    refs = [work["sampleCode"] for work in works if work["sampleCode"]]
    assert len(set(refs)) == len(refs) == 113
    assert len({w["id"] for w in works}) == len(works)
    for work in works:
        assert work["priceStatus"] == "estimate"
        assert work["source"] and work["date"]
        assert Decimal(work["directCost"]) > 0
        assert all(line["rate_source"] for line in work["lines"])
    by_system = {w["systemId"]: w for w in works if w["systemId"]}
    assert len(by_system) >= 19
    assert by_system["schlagmann_t8_365"]["directCost"] == "155.0789"
    for key, work in by_system.items():
        w = int(work["thickness"])
        a = resolve(dict(name=key, width=w, family=work["material"], role=work["wallRole"] or "party",
                         system=key, bearing=not work["nonBearing"], layers=[dict(name=key,role="core",mm=w)]))
        assert a["productRevision"] == work["productRevision"]
        assert a["productUid"] == work["lines"][1]["material_details"]["product_uid"]
    work=by_system["schlagmann_s9_365"]
    assert direct_cost(work) == "171.9544"
    assert direct_cost(by_system["schlagmann_s9_dryfix_365"]) == "172.1230"
    assert by_system["schlagmann_spz_240"]["lines"][2]["quantity_per_unit"] == "0.12"
    assert by_system["erbersdobler_hlz_112"]["lines"][1]["material_details"]["pack_size"] == "272"
    assert by_system["schlagmann_pzi_115_m5"]["nonBearing"]


def test_private_book_terms_versions_and_article_guard(monkeypatch):
    app=Flask(__name__)
    app.config.update(TESTING=True,SQLALCHEMY_DATABASE_URI="sqlite://")
    db.init_app(app)
    app.register_blueprint(work_catalog)
    with app.app_context():
        WorkCatalogRevision.__table__.create(db.engine)
    monkeypatch.setenv("VECTOPLAN_MODEL_KEY","key")
    c=app.test_client()
    headers={"X-Service-API-Key":"key"}
    url="/api/v1/cost-books/"+"a"*64
    def work(path):
        result=c.get(path,headers=headers).json
        return next(x for x in result["works"] if x.get("systemId")=="schlagmann_s9_365")
    w=work(url)
    assert c.get(url+"?samples=1",headers={"X-QS-Key":"key"}).status_code==403
    for field in ("material_details","unit","component_type"):
        modified=deepcopy(w)
        modified["lines"][1][field]={"manufacturer":"anderes Werk"} if field=="material_details" else "other"
        assert c.put(url,headers=headers,json=dict(work=modified,revision=0)).status_code==422
    w["lines"][1].update(unit_cost=7,rate_note="",rate_source="Testangebot")
    assert c.put(url,headers=headers,json=dict(work=w,revision=0)).status_code==200
    assert work(url)["directCost"]=="148.8000"
    with app.app_context():
        assert WorkCatalogRevision.query.filter_by(tenant="a"*64,revision=0).one().works
    assert work(url+"?revision=0")["directCost"]=="171.9544"
    assert work(url.replace("a"*64,"b"*64))["directCost"]=="171.9544"
    assert c.put(url,headers=headers,json=dict(work=w,revision=0)).status_code==409


def test_publishing_on_creation_requires_approval(monkeypatch):
    mod=importlib.import_module("routes.manufacturer_products")
    app=Flask(__name__)
    app.config.update(TESTING=True,SQLALCHEMY_DATABASE_URI="sqlite://")
    db.init_app(app)
    calls=[]
    def decide(permission, **kwargs):
        calls.append(permission)
        return SimpleNamespace(allowed=permission==mod.LibraryPermission.PRODUCT_VARIANT_CREATE,
                               to_dict=lambda:{})
    monkeypatch.setattr(mod,"get_authorization_service",lambda:SimpleNamespace(
        decide=decide,identity=lambda:SimpleNamespace(subject="tester")))
    monkeypatch.setattr(mod,"_resolve_family",lambda key:SimpleNamespace(id=1))
    monkeypatch.setattr(mod,"_resolve_base_variant",lambda *args:None)
    monkeypatch.setattr(mod.CreativeLibraryProductVariant,"create_from_payload",
                        staticmethod(lambda **kwargs:SimpleNamespace(status="published")))
    with app.test_request_context("/",method="POST",json={"locations":[{}],"status":"published"}):
        assert mod.create_product()[1]==403
    assert calls==[mod.LibraryPermission.PRODUCT_VARIANT_CREATE, mod.LibraryPermission.PRODUCT_VARIANT_APPROVE]
