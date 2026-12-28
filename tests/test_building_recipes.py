"""Private recipe API, using a distinct in-memory database for each test."""
from copy import deepcopy
from importlib import import_module

import pytest
import sqlalchemy as sa
from alembic.migration import MigrationContext
from alembic.operations import Operations
from flask import Flask

from extensions import db
from routes.library_definition_routes import BuildingRecipeRevision, library_definition_bp
from src.library.services import building_recipes as service


PREFIX = "/api/v1/vplib/definitions/recipes/"
URL = PREFIX + "a" * 64
OTHER = PREFIX + "b" * 64
AUTH = {"X-Service-API-Key": "local-test"}
STANDARD_COUNT = 40


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("VECTOPLAN_MODEL_KEY", "local-test")
    app = Flask(__name__)
    app.config.update(SQLALCHEMY_DATABASE_URI="sqlite://", TESTING=True)
    db.init_app(app)
    app.register_blueprint(library_definition_bp)
    with app.app_context():
        BuildingRecipeRevision.__table__.create(db.engine)
    return app.test_client()


def sample(kind="hall"):
    return dict(format=service.FORMAT, name="Testentwurf", recipe=next(
        r["recipe"] for r in service.standard_recipes() if r["recipe"]["kind"] == kind))


def test_service_auth_all_operations(client, monkeypatch):
    for path in (URL, URL + "/std-hall-standard", URL + "/std-hall-standard/1"):
        assert client.get(path).status_code == 403
        assert client.get(path, headers={"X-Service-API-Key": "wrong"}).status_code == 403
    assert client.put(URL, json=sample()).status_code == 403
    assert client.get(PREFIX + "bad-tenant", headers=AUTH).status_code == 403
    monkeypatch.delenv("VECTOPLAN_MODEL_KEY")
    assert client.put(URL, json=sample(), headers=AUTH).status_code == 403


def test_catalog_standards_and_editable_copies(client):
    response = client.get(URL, headers=AUTH)
    assert response.status_code == 200 and response.cache_control.no_store
    items = response.json["items"]
    assert len(items) == len({row["id"] for row in items}) == STANDARD_COUNT
    for item in items:
        assert item["builtin"]
        path = f"{URL}/{item['id']}"
        history = client.get(path, headers=AUTH).json["items"]
        assert history[0] == item and len(history) == item["version"]
        assert client.get(path + "/1", headers=AUTH).json == {"item": history[-1]}
        assert client.get(f"{path}/{item['version'] + 1}", headers=AUTH).status_code == 404
        kind = item["recipe"]["kind"]
        if kind not in ("house", "complex"):
            assert item["recipe"]["rise"] == (2770 if kind in ("office", "conservatory") else 3770)
        if kind == "stadium":
            assert item["recipe"]["count"] == 4 and item["recipe"]["system"] == "steel"
            assert history[1]["recipe"]["count"] == 1 and history[1]["recipe"]["rise"] == 3770
            assert history[-1]["recipe"]["count"] == 1
            if item["recipe"]["pattern"] in ("standard", "alternate"):
                assert history[-1]["recipe"]["rise"] == 6000
        if item["id"] == "std-tower-standard":
            assert history[-1]["recipe"]["rise"] == 3200
        data = {k: v for k, v in item.items() if k != "builtin"}
        assert client.put(URL, json=data, headers=AUTH).status_code == 422
        del data["id"], data["version"]
        copy = client.put(URL, json=data, headers=AUTH).json["item"]
        assert not copy["builtin"] and copy["recipe"] == item["recipe"] and copy["version"] == 1
    assert len(client.get(URL, headers=AUTH).json["items"]) == 2 * STANDARD_COUNT
    assert client.get(OTHER, headers=AUTH).json["items"] == items


@pytest.mark.parametrize("kind,title,count", [("house", "Einzelhaus", 2), ("complex", "Wohnanlage", 4)])
def test_residential_standards_and_private_history(client, kind, title, count):
    for pattern, label in (("standard", "Standard"), ("alternate", "Kompakt")):
        path = f"{URL}/std-{kind}-{pattern}/1"
        item = client.get(path, headers=AUTH).json["item"]
        assert item["name"] == f"{title} · {label}"
        assert item["recipe"] == dict(kind=kind, pattern=pattern, count=count, stage="technical",
                                      params={"automatic": False})

    entry = sample(kind)
    entry["recipe"]["count"] = 1
    first = client.put(URL, json=entry, headers=AUTH).json["item"]
    update = dict(entry, id=first["id"], version=1)
    update["recipe"].update(pattern="alternate", count=30, params={"automatic": True})
    second = client.put(URL, json=update, headers=AUTH).json["item"]
    assert second["version"] == 2 and second["recipe"] == update["recipe"]
    assert client.put(URL, json=update, headers=AUTH).status_code == 409
    assert client.get(f"{URL}/{first['id']}/1", headers=AUTH).json["item"] == first
    assert client.get(f"{OTHER}/{first['id']}", headers=AUTH).status_code == 404


@pytest.mark.parametrize("kind", ["house", "complex"])
def test_residential_fields_are_required_and_project_independent(client, kind):
    entry = sample(kind)
    valid = entry["recipe"]
    invalid = [{k: v for k, v in valid.items() if k != missing} for missing in valid]
    invalid.extend({**valid, **patch} for patch in (
        dict(pattern="large"), dict(stage="form"), dict(count=True), dict(count=1.5),
        dict(count=0), dict(count=31), dict(grid=6000), dict(rise=2645),
        dict(system="masonry"), dict(roofSystem="timber"), dict(ring=[]),
        dict(params=None), dict(params={}), dict(params={"automatic": 1}),
        dict(params={"automatic": "false"}), dict(params={"automatic": True, "path": []}),
    ))
    for recipe in invalid:
        assert client.put(URL, json=dict(entry, recipe=recipe), headers=AUTH).status_code == 422, recipe
    assert len(client.get(URL, headers=AUTH).json["items"]) == STANDARD_COUNT


def test_private_revisions_and_recovery(client):
    data = sample()
    data["recipe"]["params"] = dict(wingSystem="timber", gateOffset=12000, axisShift=-500)
    first = client.put(URL, json=data, headers=AUTH).json["item"]
    key = first["id"]
    patch = dict(data, name="Zweiter Stand", id=key, version=1)
    patch["recipe"]["params"]["wingSystem"] = "steel"
    second = client.put(URL, json=patch, headers=AUTH).json["item"]
    assert second["id"] == key and second["version"] == 2
    assert client.put(URL, json=patch, headers=AUTH).status_code == 409
    assert client.put(OTHER, json=dict(patch, version=2), headers=AUTH).status_code == 409
    for suffix in ("", "/1", "/2"):
        assert client.get(f"{OTHER}/{key}{suffix}", headers=AUTH).status_code == 404
    assert client.get(URL, headers=AUTH).json["items"][0] == second
    assert client.get(f"{URL}/{key}", headers=AUTH).json["items"] == [second, first]
    old = client.get(f"{URL}/{key}/1", headers=AUTH).json["item"]
    assert old == first and old["recipe"]["params"]["wingSystem"] == "timber"
    assert client.get(f"{URL}/{key}/3", headers=AUTH).status_code == 404
    assert client.get(f"{URL}/{key}/9999999999", headers=AUTH).status_code == 404
    assert client.get(f"{URL}/{key}/xyz", headers=AUTH).status_code == 400
    assert client.get(f"{URL}/{key}/0", headers=AUTH).status_code == 400


def test_primary_key_collision_is_rolled_back(client, monkeypatch):
    first = client.put(URL, json=sample(), headers=AUTH).json["item"]
    same_id = service.uuid.UUID(first["id"])
    monkeypatch.setattr(service.uuid, "uuid4", lambda: same_id)
    with client:
        assert client.put(URL, json=sample("office"), headers=AUTH).status_code == 409
        assert client.get(URL, headers=AUTH).json["items"][0] == first


@pytest.mark.parametrize("kind,patch", [
    ("hall", dict(count=True)), ("hall", dict(count=1)), ("hall", dict(rise=2999)),
    ("hall", dict(params={"gateWidth": 999})), ("hall", dict(params={"wingSystem": "masonry"})),
    ("hall", dict(stage="execute")), ("hall", dict(system="masonry")),
    ("hospital", {}), ("office", dict(roofSystem="masonry")), ("office", dict(grid=2499)),
    ("school", dict(params={"path": []})), ("office", dict(ring=[])),
    ("office", dict(geometry={"mesh_mm": {}})), ("tower", dict(count=30, rise=4001)),
    ("tower", dict(params={"twist": float("inf")})), ("tower", dict(params={"twist": True})),
    ("culture", dict(params={"open": 1})), ("university", dict(params={"campus": []})),
    ("university", dict(params={"courtIndex": 8})), ("university", dict(params={"minWeb": 49})),
    ("stadium", dict(count=2)), ("stadium", dict(params={"sectorIndex": 25})), ("stadium", dict(params={"sectors": 97})),
    ("stadium", dict(params={"sectorRows": 1.5})), ("stadium", dict(params={"sectorSystem": {}})),
])
def test_bad_parameters_rejected_atomically(client, kind, patch):
    entry = sample("hall" if kind == "hospital" else kind)
    entry["recipe"].update(kind=kind, **patch)
    assert client.put(URL, json=entry, headers=AUTH).status_code == 422
    assert len(client.get(URL, headers=AUTH).json["items"]) == STANDARD_COUNT


def test_rejects_non_recipe_data(client):
    for patch in ({"format": "vectoplan-recipe/2"}, {"version": True}, {"name": " "},
                  {"name": "<b>"}, {"name": "a" * 101}, {"name": "\ud800"}, {"id": "../models"},
                  {"version": 1}, {"tenant": OTHER}, {"model": {}}, {"projectId": "p1"}):
        assert client.put(URL, json={**sample(), **patch}, headers=AUTH).status_code == 422
    assert client.put(URL, data="{}", headers=AUTH).status_code == 400
    assert client.put(URL, data="[", content_type="application/json", headers=AUTH).status_code == 400
    assert client.put(URL, json={"name": "a" * 8193}, headers=AUTH).status_code == 413
    assert len(client.get(URL, headers=AUTH).json["items"]) == STANDARD_COUNT


@pytest.mark.parametrize("kind,params", [
    ("university", {"campus": True, "courtIndex": 3, "courtX": 450,
                    "courtEdits": {"1": {"courtX": -150, "courtZ": 200}, "7": {"radiusX": 1200, "radiusZ": 900}}}),
    ("stadium", {"sectors": 96, "sectorIndex": 5, "sectorRows": 1,
                 "sectorEdits": {str(i): {"sectorRows": 2, "sectorSystem": "concrete"} for i in range(1, 97)}}),
])
def test_local_edits_survive_revision_change(client, kind, params):
    data = sample(kind)
    data["recipe"]["params"] = params
    first = client.put(URL, json=data, headers=AUTH).json["item"]
    assert first["recipe"]["params"] == params
    updated = deepcopy(data)
    updated.update(id=first["id"], version=1)
    group = "courtEdits" if kind == "university" else "sectorEdits"
    del updated["recipe"]["params"][group]["1"]
    second = client.put(URL, json=updated, headers=AUTH).json["item"]
    assert second["recipe"] == updated["recipe"]
    assert client.get(f"{URL}/{first['id']}/1", headers=AUTH).json["item"] == first


@pytest.mark.parametrize("kind,params", [
    ("university", {"courtEdits": {"3": {"amplitude": 200}}}),
    ("university", {"courtEdits": {"1": {"radiusZ": 99}}}),
    ("university", {"courtEdits": {"2": {"courtX": 98001}}}),
    ("university", {"courtEdits": {"7": {"geometry": []}}}),
    ("university", {"courtEdits": {"8": {}}}),
    ("university", {"courtEdits": {"01": {}}}),
    ("university", {"courtEdits": {"1": []}}),
    ("university", {"courtEdits": []}),
    ("university", {"sectorEdits": {}}),
    ("office", {"courtEdits": {}}),
    ("stadium", {"sectorEdits": {"0": {}}}),
    ("stadium", {"sectorEdits": {"25": {}}}),
    ("stadium", {"sectors": 8, "sectorEdits": {"9": {"sectorRows": 2}}}),
    ("stadium", {"sectors": [], "sectorEdits": {"9": {"sectorRows": 2}}}),
    ("stadium", {"sectors": 96, "sectorEdits": {"96": {"sectorRows": 13}}}),
    ("stadium", {"sectorEdits": {"__proto__": {}}}),
    ("stadium", {"sectorEdits": {"1": {"sectorSystem": "masonry"}}}),
    ("stadium", {"sectorEdits": {"1": {"sectorSystem": True}}}),
])
def test_bad_local_edit_never_drops_or_reassigns_an_index(client, kind, params):
    data = sample(kind)
    data["recipe"]["params"] = params
    assert client.put(URL, json=data, headers=AUTH).status_code == 422
    assert len(client.get(URL, headers=AUTH).json["items"]) == STANDARD_COUNT


def test_tower_decimal_twist_and_defaults(client):
    entry = sample("tower")
    entry["recipe"].pop("stage")
    entry["recipe"]["params"] = dict(twist=17.5)
    before = deepcopy(entry)
    assert service.validate(entry)["recipe"]["stage"] == "form" and entry == before
    reply = client.put(URL, json=entry, headers=AUTH)
    assert reply.json["item"]["recipe"]["params"]["twist"] == 17.5


def test_additive_migration_and_rollback(monkeypatch):
    revision = import_module("migrations.versions.f1b5b6221d8a_building_recipes")
    engine = sa.create_engine("sqlite://")
    with engine.begin() as conn:
        monkeypatch.setattr(revision, "op", Operations(MigrationContext.configure(conn)))
        revision.upgrade()
        table = BuildingRecipeRevision.__table__
        assert {c["name"] for c in sa.inspect(conn).get_columns(table.name)} == set(table.columns.keys())
        assert sa.inspect(conn).get_pk_constraint(table.name)["constrained_columns"] == ["tenant", "recipe_id", "version"]
        revision.downgrade()
        assert not sa.inspect(conn).has_table(table.name)


def test_lv_rules_by_material():
    from routes.work_catalog import lv_targets
    records = lv_targets()["featureRules"]
    titles = {(r["role"], r["material"]): r["title"] for r in records}
    assert len(titles) == len(records) == 19
    assert titles["wall", "glass"] == "16" and titles["wall", "brick"] == "06"
    assert titles["slab", "concrete"] == "05" and titles["beam", "engineered_wood"] == "12"
    assert titles["roof", "steel"] == "18" and ("roof", "aluminium") not in titles
