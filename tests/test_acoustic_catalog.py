"""Check the real catalogue and the stable ID contract shared with Schall."""
from src.library.services.acoustic_materials import acoustic_catalog
from src.library.services.thermal_materials import thermal_catalog
from src.library.services.assemblies import DESIGN, resolve
import pytest


def test_references_are_stable_and_materials_share_density():
    data = acoustic_catalog()
    assert data["schema"] == "vplib.acoustic.v1"
    assert data["fingerprint"] == acoustic_catalog()["fingerprint"]
    densities = {m["id"]: m["density_kg_m3"] for m in thermal_catalog()["materials"]}
    assert densities == {m["id"]: m["density_kg_m3"] for m in data["materials"]}
    assert "spz" not in {a for m in data["materials"] for a in m["aliases"]}


def test_spz_is_a_family_not_a_universal_rating():
    systems = [s for s in acoustic_catalog()["systems"] if s["family"] == "spz"]
    assert {s["width_mm"]: s["rw_db"] for s in systems} == {175: 56.9, 240: 60.8, 300: 63.6}
    assert all(s["source"].startswith("https://") and s["rdk"] and s["conditions"] for s in systems)


def test_families_reference_catalog_materials_and_separate_spz_from_generic_brick():
    data = acoustic_catalog()
    families = data["families"]
    assert {s["family"] for s in data["systems"]} <= families.keys()
    assert "planningMaterial" not in families["spz"]
    assert families["concrete"]["method"] == "solidConcrete"
    assert families["concrete"]["planningMaterial"] in {m["id"] for m in data["materials"]}


@pytest.mark.parametrize("system", acoustic_catalog()["systems"], ids=lambda s:s["id"])
def test_assembly_pins_system_and_rejects_mismatched_cad(system):
    row = dict(name=system["name"], role=system.get("role", "party"), family=system["family"],
               width=system["width_mm"], bearing=not system.get("nonBearing"), system=system["id"],
               layers=[dict(name=system["name"], role="core", mm=system["width_mm"])])
    saved = resolve(row)
    assert resolve(saved) == saved
    assert saved["product"] == system
    if system.get("nonBearing"):
        assert system["id"] not in DESIGN["masonry"] and "designRevision" not in saved
    else:
        assert saved["designRevision"] == DESIGN["revision"]
        props = DESIGN["masonry"][system["id"]]
        assert props["fk"] > 0 and props["strengthClass"] > 0
    assert saved["layers"][0]["weight_kn_m3"] == system["weight_kn_m3"]
    assert "density_kg_m3" not in saved["layers"][0]
    with pytest.raises(ValueError):
        resolve(dict(row, width=row["width"]+1))
    with pytest.raises(ValueError):
        resolve(dict(row, rw=system["rw_db"] or 42))
    junctions=DESIGN["junctions"]
    if system["id"] in junctions["systems"]:
        spec=junctions["systems"][system["id"]]
        assert (system["width_mm"],system["rw_db"])==(spec["width"],spec["rw"])
        assert float(system["rdk"].replace(",","."))==spec["rdk"]
        for key in spec["details"]:
            with pytest.raises(ValueError,match="Prüfberichts"):
                resolve(dict(row,junctionRevision=junctions["revision"],junctionValues={key:{}}))
            with pytest.raises(ValueError,match="Anschlussdetail"):
                resolve(dict(row,junctionValues={key:{}}))
    if system.get("nonBearing"):
        with pytest.raises(ValueError):
            resolve(dict(row, bearing=True))


@pytest.mark.parametrize("role,finish,width", [("plate",160,200), ("base",170,250)])
def test_floor_recipe_for_cad_dimensions(role,finish,width):
    recipe=DESIGN["floor"]
    layers=[dict(l) for l in recipe["layers"]]
    layers[-1]["mm"]=width
    layers[-2]["mm"]=finish-sum(l["mm"] for l in layers[:-2])
    saved=resolve(dict(name=recipe["name"], family="concrete", role=role, finishMm=finish,
                       width=width, layers=layers, source=recipe["source"], floating=True))
    assert resolve(saved)==saved
    assert all(l["thermal_conductivity_w_mk"] and l["density_kg_m3"] for l in saved["layers"])
    assert saved["layers"][2]["dynamic_stiffness_mn_m3"]==19
    layers[1],layers[2]=layers[2],layers[1]
    with pytest.raises(ValueError):
        resolve(dict(saved,layers=layers))
