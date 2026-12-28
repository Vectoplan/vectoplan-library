from copy import deepcopy
from types import SimpleNamespace
import importlib

from extensions import db
from flask import Flask
from sqlalchemy import Integer
from models import import_all_models
from models.creative_library import CreativeLibraryProductVariant as Product
from models.creative_library import CreativeLibraryItem as Family
from models.creative_library import CreativeLibraryProductAvailability as Location
from models.manufacturer_registry import ManufacturerOrganization as Manufacturer


def test_preview_import_conflict_and_retraction(monkeypatch):
    import_all_models()
    mod = importlib.import_module("routes.manufacturer_products")
    app = Flask(__name__)
    app.config.update(SQLALCHEMY_DATABASE_URI="sqlite://", TESTING=True)
    db.init_app(app)
    app.register_blueprint(mod.manufacturer_products_bp)
    monkeypatch.setattr(mod,"get_authorization_service",lambda:SimpleNamespace(
        provider=SimpleNamespace(name="open_source_allow_all"), identity=lambda:SimpleNamespace(subject="author"),
        decide=lambda *a,**kw: SimpleNamespace(allowed=True)))
    with app.app_context():
        for model in (Family, Manufacturer, Product, Location):
            # SQLite rowid requires the exact INTEGER spelling.
            monkeypatch.setattr(model.__table__.c.id,"type",Integer())
            model.__table__.create(db.engine)
        db.session.add(Manufacturer(uid="m1", organization_key="werk", name="Werk GmbH", owner_subject="author"))
        db.session.add(Family(id=10, vplib_uid="vplib:test", family_id="masonry.wall.block",
                              family_slug="wall", package_id="masonry.wall.block", name="Ziegel"))
        db.session.commit()
    client = app.test_client()
    path = "/api/v1/vplib/manufacturer-products"
    def send(payload):
        return client.post(path+"/import", json=payload)
    data = dict(family_ref="10", manufacturer_org_id="m1", source="Blatt 1", date="2026-10-01",
                items=[dict(sku=f"P{i}", product_name="Teststein", properties={"mm":115},
                            locations=[dict(name="Werk", radius_km=50)]) for i in range(3)])
    assert send(dict(data, items=data["items"]*2)).status_code==422
    assert send(dict(data, action="apply")).status_code==409
    staged=send(data)
    assert staged.status_code==200, staged.json
    assert client.get(path).json["count"]==0
    data.update(action="apply", batch=staged.json["batch"])
    assert send(data).json["saved"]==3
    assert send(data).json["saved"]==0
    page=client.get(path+"?limit=2&q=Teststein").json
    assert all(p["status"]=="draft" for p in page["items"])
    assert page["nextOffset"]==2
    assert client.get(path+"?limit=2&offset=2").json["count"]==1
    conflict=deepcopy(data)
    conflict["items"][0]["properties"]["mm"]=240
    staged=send(dict(conflict, action="preview")).json
    assert staged["conflicts"] and staged["items"][0]["fields"]==["properties_json"]
    assert send(dict(conflict,batch=staged["batch"])).status_code==409
    with app.app_context():
        Product.query.filter_by(sku="P0").first().status="approved"
        db.session.commit()
    assert send(dict(data, action="withdraw")).status_code==409
    with app.app_context():
        assert Product.query.filter_by(active=True).count()==3
        Product.query.filter_by(sku="P0").first().status="draft"
        db.session.commit()
    assert send(dict(data, action="withdraw")).json["saved"]==3
    assert client.get(path).json["count"]==0
    assert client.get(path+"?include_inactive=true").json["count"]==3
