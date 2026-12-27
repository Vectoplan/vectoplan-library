from copy import deepcopy

from extensions import db
from flask import Flask
from routes.work_catalog import variants, work_catalog


def test_facade_work_suggestions_have_units_and_no_prices():
    from routes.work_catalog import derived_works

    facade = {w["role"]: w for w in derived_works() if w["role"].startswith("facade_")}
    assert len(facade) == 32
    for role, work in facade.items():
        linear = role in ("facade_mullion", "facade_transom", "facade_edge", "facade_girt", "facade_guard")
        assert work["lvTarget"] == "19"
        assert work["measure"] == ("length" if linear else "area")
        line, = work["lines"]
        assert line["unit"] == ("m" if linear else "m²")
        assert not float(line.get("unit_cost") or 0)


def test_private_revisions_and_validation(monkeypatch):
    app = Flask(__name__)
    app.config.update(SQLALCHEMY_DATABASE_URI="sqlite://", TESTING=True)
    db.init_app(app)
    app.register_blueprint(work_catalog)
    with app.app_context():
        from routes.work_catalog import WorkCatalogRevision

        WorkCatalogRevision.__table__.create(db.engine)
    monkeypatch.setenv("VECTOPLAN_MODEL_KEY", "test")
    headers = {"X-Service-API-Key": "test"}
    url = "/api/v1/cost-books/" + "a" * 64
    client = app.test_client()
    assert client.get(url).status_code == 403
    original = client.get(url, headers=headers).json
    assert len(variants()) >= 362
    targets={(v["family"].split(".")[-1],v["thickness"]):v["lvTarget"] for v in variants()}
    assert targets["perimeterdaemmung",120]=="05"
    assert targets["frostschutzschicht",150]=="03"
    assert targets["streifenfundament",1000]=="05"
    wall = next(w for w in original["works"] if w["variant"] == "240_mm")
    assert original["lvTargets"]["template"] == "hochbau-neubau"
    assert original["lvTargets"]["extras"]["15"] == "Türen und Tore"
    assert wall["lvTarget"] == "06"
    work = deepcopy(wall)
    work["lvTarget"] = "06.030"
    work["lines"][0].update(quantity_per_unit="0,5", unit_cost="50")
    data = dict(work=work, revision=0)
    saved = client.put(url, json=data, headers=headers)
    assert saved.status_code == 200 and saved.json["revision"] == 1
    assert next(w for w in saved.json["works"] if w["id"] == wall["id"])["lvTarget"] == "06.030"
    invalid = dict(work, lvTarget="item_other_lv")
    assert client.put(url, json=dict(work=invalid, revision=1), headers=headers).status_code == 422
    assert client.put(url, json=data, headers=headers).status_code == 409
    assert client.get(url + "?revision=0", headers=headers).json == original
    assert client.get(url.replace("a" * 64, "b" * 64), headers=headers).json == original
    work["lines"][0].update(unit_cost="-4")
    assert client.put(url, json=dict(data, revision=1), headers=headers).status_code == 422
    work["lines"][0].update(unit_cost="51", resource="L01")
    assert client.put(url, json=dict(data, revision=1), headers=headers).status_code == 200
    work["id"] = "second"
    work["lines"][0].update(unit_cost="60")
    updated = client.put(url, json=dict(data, revision=2, updateRates=True), headers=headers)
    original_id = wall["id"]

    def rate(response):
        return next(
            w["lines"][0]["unit_cost"] for w in response.json["works"] if w["id"] == original_id
        )

    assert rate(updated) == "60"
    assert rate(client.get(url + "?revision=2", headers=headers)) == "51"


def test_derived_work_profiles_are_unpriced_and_have_lv_targets():
    from routes.work_catalog import derived_works, lv_targets
    works = {w["id"]: w for w in derived_works()}
    assert works["model-roller_box"]["measure"] == works["model-blind_box"]["measure"] == "length"
    for role in ("window", "insect_screen", "interior_sill", "exterior_sill"):
        assert works["model-"+role]["measure"] == "length"
        assert works["model-"+role]["lvTarget"] == "16"
    assert works["model-edge_strip"]["lvTarget"] == "11"
    assert works["model-perimeter_insulation"]["measure"] == "area"
    for material in lv_targets()["finishes"]:
        assert works["model-floor_finish-" + material]["lvTarget"] == "17"
    assert all(w["lines"][0]["unit_cost"] is None for w in works.values())
