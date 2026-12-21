"""Versioned building-physics definitions for the CAD/Energie planning gateway."""
import json
from pathlib import Path


def thermal_catalog():
    path = Path(__file__).resolve().parents[1] / "definitions/data/thermal_materials.v1.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    seen = set()
    for entry in data["materials"]:
        if (not entry["source"] or entry["status"] not in ("planning", "design")
                or not 0 < entry["thermal_conductivity_w_mk"] <= 500
                or not 0 < entry["density_kg_m3"] <= 30000):
            raise ValueError("Materialkennwerte und Herkunft prüfen.")
        for alias in [entry["id"], *entry["aliases"]]:
            if not alias or alias.casefold() in seen:
                raise ValueError("Materialkennung muss eindeutig sein.")
            seen.add(alias.casefold())
    return data
