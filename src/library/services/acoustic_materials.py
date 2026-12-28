"""Material references shared with CAD. Acoustic values belong to complete wall systems."""
import hashlib
import json
from pathlib import Path

from .thermal_materials import thermal_catalog


def acoustic_catalog():
    path = Path(__file__).resolve().parents[1] / "definitions/data/acoustic_materials.v1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["materials"] = [
        {key: m[key] for key in ("id", "name", "aliases", "density_kg_m3", "source", "status")}
        for m in thermal_catalog()["materials"]
    ]
    seen = {key.casefold() for m in data["materials"] for key in [m["id"], *m["aliases"]]}
    ids = {m["id"] for m in data["materials"]}
    for name, family in data["families"].items():
        if (not name or not family.get("name") or
                ("planningMaterial" in family and family["planningMaterial"] not in ids) or
                family.get("construction") not in (None, "massive", "light") or
                (family.get("method") and (name, family["method"]) != ("concrete", "solidConcrete"))):
            raise ValueError("Materialfamilie oder Rechenansatz prüfen.")
    for system in data["systems"]:
        key = system["id"].casefold()
        if (not key or key in seen or not system["source"] or not system["edition"]
                or not system["conditions"] or system["family"] not in data["families"] or not system["rdk"]
                or not 1 <= system["width_mm"] <= 10000 or not (system["rw_db"] is None and system.get("acousticStatus") == "missing"
                or type(system["rw_db"]) in (float, int) and 1 <= system["rw_db"] <= 140)
                or not 0 < system.get("weight_kn_m3", 1) <= 200
                or not 0 < system.get("thermal_conductivity_w_mk", 1) <= 500):
            raise ValueError("Akustischen Aufbau und Produktbeleg prüfen.")
        seen.add(key)
    for row in data["floorInsulation"] + data["components"]:
        key = row["id"].casefold()
        if not key or key in seen or not all(row.get(k) for k in ("name","conditions","source")):
            raise ValueError("Produktbezug der Schallschutzkomponente prüfen.")
        if "stiffness" in row:
            if not row["stiffness"] or any(int(mm)<=0 or not 0<s<=500 for mm,s in row["stiffness"].items()):
                raise ValueError("Lieferdicke und dynamische Steifigkeit prüfen.")
        elif row["kind"] not in ("unit","window","plant","flight"):
            raise ValueError("Schallschutzfunktion prüfen.")
        seen.add(key)
    canonical = json.dumps(data, sort_keys=True, allow_nan=False).encode()
    data["fingerprint"] = hashlib.sha256(canonical).hexdigest()[:16]
    return data
