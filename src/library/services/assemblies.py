"""Resolve catalog references at save time. All dimensions in mm, SI material properties."""
import hashlib
import json
from pathlib import Path
from .acoustic_materials import acoustic_catalog
from .thermal_materials import thermal_catalog

SLABS = {"plate", "base", "cap"}
WALLS = {"party", "stair", "shaft", "interior", "exterior"}
FINISH = {"cover", "cement_screed", "calcium_sulphate_screed", "impact", "insulation", "fill"}
PROPERTIES = {"density_kg_m3": 25000, "thermal_conductivity_w_mk": 500,
              "weight_kn_m3": 200, "dynamic_stiffness_mn_m3": 500}
DESIGN = json.loads((Path(__file__).resolve().parents[1] /
                     "definitions/data/assembly_design.v1.json").read_text(encoding="utf-8"))


def string(obj, key, limit=96, required=True):
    s = obj.get(key, "")
    if not isinstance(s, str) or len(s) > limit or (required and not s.strip()):
        raise ValueError(f"Textfeld {key} prüfen (max. {limit} Zeichen).")
    return s.strip()


def number(value, maximum, zero=False):
    if type(value) not in (int, float) or not 0 <= value <= maximum or (value == 0 and not zero):
        raise ValueError(f"Zahlenwert außerhalb des gültigen Bereichs (bis {maximum}).")
    return value


def junction_values(data, system, role):
    rules = DESIGN["junctions"]
    allowed = rules["systems"].get(system, {}).get("details", {})
    values = data.get("junctionValues", {})
    if not isinstance(values, dict) or (values and (role != "exterior" or
            data.get("junctionRevision") != rules["revision"] or not set(values) <= allowed.keys())):
        raise ValueError("Anschlussdetail, Produkt und Stand der Library prüfen.")
    result = {}
    for key, row in values.items():
        if not isinstance(row, dict) or row.get("applicable") is not True:
            raise ValueError("Geltung des Prüfberichts für alle passenden Anschlüsse bestätigen.")
        if any(type(row.get(k)) not in (int, float) or not -20 <= row[k] <= 80 for k in ("Ff", "corner")):
            raise ValueError("K Ff und symmetrischen Eckwert K Fd = K Df in dB angeben.")
        result[key] = dict(Ff=row["Ff"], corner=row["corner"], applicable=True,
                           source=string(row, "source", 300), conditions=string(row, "conditions", 300))
    return result


def product_revision(row):
    # Price edits and changes to other systems must not invalidate signed-off inputs.
    data = [row, DESIGN["masonry"].get(row["id"])]
    return hashlib.sha256(json.dumps(data, sort_keys=True, allow_nan=False).encode()).hexdigest()[:24]


def resolve(data):
    thermal, acoustic = thermal_catalog(), acoustic_catalog()
    materials = {m["id"]: m for m in thermal["materials"]}
    impact = {m["id"]: m for m in acoustic["floorInsulation"]}
    systems = {m["id"]: m for m in acoustic["systems"]}
    role = string(data, "role")
    family = string(data, "family")
    width = number(data.get("width"), 5000)
    finish = number(data.get("finishMm", 0), 1500, True)
    bearing = data.get("bearing")
    if (role not in SLABS | WALLS or family not in acoustic["families"]
            or (role in SLABS and family != "concrete") or (finish and role not in ("plate", "base"))
            or (role in WALLS and type(bearing) is not bool) or (role in SLABS and bearing is not None)):
        raise ValueError("CAD-Bauteiltyp prüfen.")
    result = dict(name=string(data, "name", 72), role=role, family=family, width=width,
                  finishMm=finish, bearing=bearing, source=string(data, "source", 300, False),
                  thermalRevision=thermal["revision"], acousticRevision=acoustic["revision"], layers=[])
    rows = data.get("layers")
    if not isinstance(rows, list) or not 1 <= len(rows) <= 24:
        raise ValueError("Ein Aufbau enthält 1 bis 24 Schichten.")
    core = []
    system = string(data, "system", 80, False)
    for raw in rows:
        if not isinstance(raw, dict):
            raise ValueError("Schicht prüfen.")
        kind = string(raw, "role")
        if kind != "core" and (not finish or kind not in FINISH or core):
            raise ValueError("Bodenaufbau zuerst, danach den Rohbau eintragen.")
        mm = number(raw.get("mm"), 5000)
        if mm < .01:
            raise ValueError("Schichtdicke ab 0,01 mm eintragen.")
        ref = string(raw, "material", 80, False)
        layer = dict(role=kind, mm=mm, material=ref)
        if ref in materials:
            m = materials[ref]
            layer.update({key: m[key] for key in ("name", "source", "status", "density_kg_m3",
                                                "thermal_conductivity_w_mk")})
        elif ref in impact:
            m = impact[ref]
            stiffness = m["stiffness"].get(str(int(mm))) if mm == int(mm) else None
            if kind != "impact" or not stiffness:
                raise ValueError("Trittschalldämmung und belegte Lieferdicke prüfen.")
            layer.update(name=m["name"], source=m["source"], dynamic_stiffness_mn_m3=stiffness)
        elif ref:
            raise ValueError("Unbekannte Materialreferenz.")
        else:
            layer["name"] = string(raw, "name", 72)
        if system in systems and kind == "core":
            product = systems[system]
            layer.update({key: product[key] for key in ("source", "weight_kn_m3", "thermal_conductivity_w_mk")
                          if key in product})
        for key, maximum in PROPERTIES.items():
            if raw.get(key) is None or key in layer:
                continue
            if key == "dynamic_stiffness_mn_m3" and kind != "impact":
                raise ValueError("Dynamische Steifigkeit nur bei Trittschalldämmung.")
            if not result["source"]:
                raise ValueError("Bei eigenen Kennwerten bitte den Beleg angeben.")
            layer[key] = number(raw[key], maximum)
            if ((key == "thermal_conductivity_w_mk" and layer[key] < .001)
                    or (key in ("density_kg_m3", "weight_kn_m3") and layer[key] < .01)
                    or (kind != "core" and key == "weight_kn_m3" and layer[key] > 100)):
                raise ValueError("Kennwert außerhalb des Rechenbereichs.")
            layer["projectSource"] = result["source"]
        if kind == "core":
            core.append(layer)
        result["layers"].append(layer)
    if not core or abs(sum(x["mm"] for x in core) - width) > .01 or abs(
            sum(x["mm"] for x in result["layers"] if x["role"] != "core") - finish) > .01:
        raise ValueError("Rohbau und Bodenaufbau müssen den CAD-Dicken entsprechen.")
    if system:
        row = systems.get(system)
        if (not row or role not in WALLS or row["family"] != family or row["width_mm"] != width
                or row.get("role", role) != role or (row.get("nonBearing") and bearing)
                or len(core) != 1 or core[0]["material"]):
            raise ValueError("Wandsystem passt nicht zu CAD-Typ, Tragfunktion oder Schichtaufbau.")
        core[0]["name"] = row["name"]
        result.update(system=system, product=row, productRevision=product_revision(row),
                      productUid="vplib:" + system)
        if "rw" in data and data["rw"] is not None:
            raise ValueError("Direktwert ist an das Wandsystem gebunden.")
        if system in DESIGN["masonry"]:
            result["designRevision"] = DESIGN["revision"]
    details = junction_values(data, system, role)
    if details:
        result.update(junctionValues=details, junctionRevision=DESIGN["junctions"]["revision"])
    if data.get("floating"):
        roles = [l["role"] for l in result["layers"] if l["role"] != "core"]
        while roles and roles[0] == "cover":
            roles.pop(0)
        if (data["floating"] is not True or not result["source"] or len(roles) < 2
                or not roles[0].endswith("_screed") or roles[1] != "impact"
                or any(k not in ("insulation", "fill") for k in roles[2:])):
            raise ValueError("Schwimmenden Estrich auf einer durchgehenden Trittschalldämmung mit Beleg angeben.")
        result["floating"] = True
    for key, limit in (("rw", 140), ("bare", 160), ("impactDelta", 100)):
        if data.get(key) is None:
            continue
        if not result["source"] or system or (key != "rw" and role not in ("plate", "base")):
            raise ValueError("Akustischen Kennwert, Bauteil und Beleg prüfen.")
        result[key] = number(data[key], limit, key == "impactDelta")
    return result
