from extensions import db
from flask import Flask
from routes.work_catalog import work_catalog, clean


def test_released_products_only(monkeypatch):
    from models import import_all_models
    import_all_models()
    from models.manufacturer_registry import ManufacturerOrganization as Manufacturer
    from models.creative_library import CreativeLibraryProductVariant as Product
    app = Flask(__name__)
    app.config.update(SQLALCHEMY_DATABASE_URI="sqlite://", TESTING=True)
    db.init_app(app)
    app.register_blueprint(work_catalog)
    with app.app_context():
        Manufacturer.__table__.create(db.engine)
        Product.__table__.create(db.engine)
        db.session.add(Manufacturer(id=1, uid="m1", organization_key="werk", name="Werk GmbH",
                                    owner_subject="test"))
        for i,status in enumerate(("approved","draft","submitted","published"),1):
            db.session.add(Product(id=i, uid="test"+str(i), manufacturer_org_id="m1", family_db_id=1,
                                   product_name="Stein"+str(i), sku=str(i), status=status, visible=i!=4))
        db.session.commit()
    monkeypatch.setenv("VECTOPLAN_MODEL_KEY","test")
    client = app.test_client()
    path = "/api/v1/material-products"
    assert client.get(path).status_code==403
    reply=client.get(path+"?q=werk",headers={"X-Service-API-Key":"test"})
    assert reply.json["items"]==[dict(product_uid="test1", product="Stein1", sku="1",
                                       manufacturer="Werk GmbH", manufacturer_id="m1",wiki="")]
    work=clean(dict(id="w",name="Wand",role="wall",phase="new",measure="area",lines=[
        dict(component_type="material",unit="St",basis="area",description="Stein",id="z",
             material_details=reply.json["items"][0])]))
    assert work["lines"][0]["material_details"]["manufacturer_id"]=="m1"
    with app.app_context():
        for i in range(5,111):
            db.session.add(Product(id=i, uid="test"+str(i), manufacturer_org_id="m1", family_db_id=1,
                                   product_name="Serie", sku=str(i), status="approved", visible=True))
        db.session.commit()
    headers={"X-Service-API-Key":"test"}
    first=client.get(path,headers=headers).json
    second=client.get(path+"?offset="+str(first["nextOffset"]),headers=headers).json
    assert first["more"] and not second["more"]
    assert len({i["product_uid"] for i in first["items"]+second["items"]})==126
    s9=client.get(path+"?q=Dryfix",headers=headers).json
    assert len(s9["items"])==2 and all(r["product_revision"] for r in s9["items"])
    assert "unit_cost" not in str(s9) and "rate_source" not in str(s9)
