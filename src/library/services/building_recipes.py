"""Versioned building templates. Store intent only, never scene or project data."""

import re
import uuid
from datetime import datetime, timezone

from sqlalchemy.exc import IntegrityError

from extensions import db
from models.building_recipes import BuildingRecipeRevision as Revision


FORMAT = "vectoplan-recipe/1"
MAX_BYTES = 8192
MAX_VERSION = 2_147_483_647
# Keep the original defaults when publishing a new standard version. Every
# version remains readable by key, independent of the installed UI defaults.
FAMILIES_V1 = {
    # Label, alternatives, storeys, storey height, primary material, roof.
    "office": ("Büro", ("Atrium", "Terrassen"), 4, 3200, "concrete", "steel"),
    "hall": ("Halle", ("Fachwerk mit Büro", "Pultbinder mit Büro"), 2, 3600, "steel", "steel"),
    "culture": ("Konzerthaus", ("Faltfassade", "Fächersaal"), 2, 4000, "steel", "steel"),
    "school": ("Schule", ("Kamm", "Hof"), 2, 3200, "timber", "timber"),
    "university": ("Universität", ("Zwei Kuppen", "Wellenband"), 1, 5500, "steel", "concrete"),
    "conservatory": ("Wintergarten", ("Satteldach", "Pultdach"), 1, 3000, "steel", "steel"),
    "tower": ("Hochhaus", ("Verjüngung", "Drehung"), 12, 3200, "concrete", "steel"),
    "stadium": ("Stadion", ("Oval", "Gerundeter Ring"), 1, 6000, "concrete", "steel"),
}
# Residential templates use the existing floor planner. Height, materials
# and structural grid belong to the project, even in a user-created copy.
RESIDENTIAL_V1 = {"house": ("Einzelhaus", 2), "complex": ("Wohnanlage", 4)}
PATTERNS = ("standard", "alternate", "third", "fourth")
ADDITIONAL = {
    "office": ("Winkel", "Zwillingsriegel"), "school": ("Lernbrücke", "Lernterrassen"),
    "hall": ("Bogenträger", "Schmetterling"), "culture": ("Kristallgruppe", "Wellenhalle"),
    "tower": ("Diagrid", "Sockelturm"), "stadium": ("Ovalfachwerk", "Rahmenfachwerk"),
    "university": ("Hofkuppeln", "Terrassenwelle"), "conservatory": ("Tonnendach", "Doppelschiff"),
}
MIN_RISE = {"hall": 3000, "culture": 3000, "university": 3650, "stadium": 3500}
SYSTEMS = ("steel", "timber", "concrete")
# JSON fields and units match Automatic Plan's shared/site_dialog.js. Footprint,
# source model, nested expressions and coordinates must never cross this boundary.
PARAMETERS = {
    "hall": {
        "wingDepth": (3600, 72000), "wingSystem": SYSTEMS,
        "gateWidth": (1000, 15000), "gateHeight": (2200, 15000),
        "gateOffset": (0, 98000), "axisShift": (-12000, 12000),
    },
    "culture": {"fold": (0, 6000), "open": bool},
    "university": {
        "amplitude": (0, 10000), "campus": bool, "courtIndex": (1, 7),
        "courtX": (-98000, 98000), "courtZ": (-78000, 78000),
        "radiusX": (100, 98000), "radiusZ": (100, 78000), "minWeb": (50, 5000),
    },
    "tower": {"twist": (-90, 90)},
    "stadium": {
        "sectors": (8, 96), "sectorIndex": (1, 96), "sectorRows": (1, 12),
        "sectorSystem": SYSTEMS,
    },
}


class Conflict(Exception):
    """The expected version is no longer current."""


def _standards(legacy=False):
    for kind, (name, choices, count, rise, system, roof) in FAMILIES_V1.items():
        if not legacy:
            rise = 2770 if kind in ("office", "conservatory") else 3770
            choices = (("Faltsaal", "Fächersaal") if kind == "culture" else choices) + ADDITIONAL[kind]
        for pattern, title in zip(PATTERNS, choices):
            recipe = dict(kind=kind, pattern=pattern, count=count, rise=rise, grid=6000,
                          system=system, roofSystem=roof, stage="form", params={})
            yield f"{name} · {title}", recipe
    for kind, (name, count) in RESIDENTIAL_V1.items():
        if legacy:
            continue
        for pattern, title in zip(PATTERNS, ("Standard", "Kompakt", "Großzügig", "Langhaus")):
            recipe = dict(kind=kind, pattern=pattern, count=count, stage="technical", params={"automatic": False})
            yield f"{name} · {title}", recipe


def standard_recipes(legacy=False, *, previous_stadium=False):
    for name, recipe in _standards(legacy):
        revised = not legacy and recipe["kind"] in FAMILIES_V1 and recipe["pattern"] in PATTERNS[:2]
        version = 2 if revised else 1
        if previous_stadium and recipe["kind"] != "stadium":
            continue
        if not legacy and not previous_stadium and recipe["kind"] == "stadium":
            recipe.update(count=4, system="steel")
            version += 1
        yield dict(format=FORMAT, name=name, recipe=recipe,
                   id=f"std-{recipe['kind']}-{recipe['pattern']}", version=version, builtin=True)


def _valid_param(key, value, bounds):
    if bounds is bool:
        return type(value) is bool
    if bounds is SYSTEMS:
        return value in SYSTEMS
    if bounds is None:
        return False
    numeric = type(value) is int or (key == "twist" and type(value) is float)
    return numeric and bounds[0] <= value <= bounds[1]


def _validate_parameters(kind, params):
    # Validate ordinary fields first. In particular, "sectors" must be an
    # integer in range before it can bound the per-sector index map.
    allowed = {"facade": bool, **PARAMETERS.get(kind, {})}
    indexed = {
        "university": ("courtEdits", {"courtX", "courtZ", "radiusX", "radiusZ"}),
        "stadium": ("sectorEdits", {"sectorRows", "sectorSystem"}),
    }
    group, fields = indexed.get(kind, (None, set()))
    for key, value in params.items():
        if key != group and not _valid_param(key, value, allowed.get(key)):
            raise ValueError("Unbekannte oder ungültige Musterparameter.")
    if params.get("sectorIndex", 1) > params.get("sectors", 24):
        raise ValueError("Sektor liegt außerhalb des eingestellten Rings.")
    if group not in params:
        return
    edits = params[group]
    maximum = 7 if kind == "university" else params.get("sectors", 24)
    if not isinstance(edits, dict) or len(edits) > maximum:
        raise ValueError("Einzeländerungen für Höfe oder Sektoren prüfen.")
    for index, values in edits.items():
        if (not isinstance(index, str) or not re.fullmatch("[1-9][0-9]?", index)
                or int(index) > maximum or not isinstance(values, dict)
                or any(k not in fields or not _valid_param(k, v, allowed[k]) for k, v in values.items())):
            raise ValueError("Hof- oder Sektornummer und Werte der Einzeländerung prüfen.")


def validate(data):
    if (not isinstance(data, dict) or data.get("format") != FORMAT
            or data.keys() - {"format", "name", "recipe", "id", "version"}):
        raise ValueError("Nur benannte, projektunabhängige Muster der Version 1 werden unterstützt.")
    name = data.get("name")
    if (not isinstance(name, str) or not name.strip()
            or any(not c.isprintable() or c in "<>" for c in name)
            or len(name.encode("utf-16-le")) > 200):
        raise ValueError("Einen Musternamen mit bis zu 100 Zeichen eingeben.")
    recipe = data.get("recipe")
    fields = {"kind", "pattern", "count", "rise", "grid", "system", "roofSystem", "stage", "params"}
    if not isinstance(recipe, dict) or recipe.keys() - fields:
        raise ValueError("Unbekannte Musterfelder oder projektspezifische Daten.")
    kind = recipe.get("kind")
    if not isinstance(kind, str):
        raise ValueError("Gebäudefamilie prüfen.")
    if kind in RESIDENTIAL_V1:
        params = recipe.get("params")
        if (recipe.keys() != {"kind", "pattern", "count", "stage", "params"}
                or recipe["pattern"] not in PATTERNS or recipe["stage"] != "technical"
                or type(recipe["count"]) is not int or not 1 <= recipe["count"] <= 30
                or not isinstance(params, dict) or params.keys() != {"automatic"}
                or type(params["automatic"]) is not bool):
            raise ValueError("Wohnmuster benötigt eine Grundform, 1 bis 30 Geschosse und den Geschossmodus.")
        return dict(format=FORMAT, name=name.strip(), recipe={**recipe, "params": dict(params)})
    if kind not in FAMILIES_V1:
        raise ValueError("Gebäudefamilie prüfen.")
    count, rise, grid = (recipe.get(k) for k in ("count", "rise", "grid"))
    if (not all(type(v) is int for v in (count, rise, grid)) or not 1 <= count <= 30
            or (kind not in ("school", "office", "tower", "stadium") and count != FAMILIES_V1[kind][2])
            or (kind == "stadium" and count not in (1, 4))
            or not MIN_RISE.get(kind, 2200) <= rise <= 8000 or count * rise > 120000
            or not 2500 <= grid <= 15000):
        raise ValueError("Geschosse, Höhe oder Raster außerhalb des Musterbereichs.")
    wall = recipe.get("system")
    if (recipe.get("pattern") not in PATTERNS
            or recipe.get("stage", "form") not in ("form", "technical")
            or recipe.get("roofSystem") not in SYSTEMS
            or (wall not in SYSTEMS and not (kind in ("office", "school") and wall == "masonry"))):
        raise ValueError("Variante, Ebene oder Material prüfen.")
    params = recipe.get("params", {})
    if not isinstance(params, dict):
        raise ValueError("Musterparameter als Objekt übergeben.")
    _validate_parameters(kind, params)
    return dict(format=FORMAT, name=name.strip(), recipe={"stage": "form", "params": {}, **recipe})


def list_recipes(tenant):
    heads = (db.session.query(Revision.recipe_id, db.func.max(Revision.version).label("version"))
             .filter_by(tenant=tenant).group_by(Revision.recipe_id).subquery())
    rows = (Revision.query.filter_by(tenant=tenant)
            .join(heads, (heads.c.recipe_id == Revision.recipe_id) & (heads.c.version == Revision.version))
            .order_by(Revision.created.desc(), Revision.recipe_id))
    return [r.as_item() for r in rows] + list(standard_recipes())


def history(tenant, key, version=None):
    if key.startswith("std-"):
        editions = (standard_recipes(), standard_recipes(previous_stadium=True), standard_recipes(legacy=True))
        return [r for edition in editions for r in edition if r["id"] == key and version in (None, r["version"])]
    if not re.fullmatch("[a-f0-9]{32}", key) or (version is not None and not 1 <= version <= MAX_VERSION):
        return []
    rows = Revision.query.filter_by(tenant=tenant, recipe_id=key)
    if version is not None:
        rows = rows.filter_by(version=version)
    return [r.as_item() for r in rows.order_by(Revision.version.desc())]


def publish(tenant, data):
    payload = validate(data)
    key, version = data.get("id"), data.get("version", 0)
    if (type(version) is not int or not 0 <= version < MAX_VERSION
            or (key is None and version != 0)
            or (key is not None and (not isinstance(key, str) or not re.fullmatch("[a-f0-9]{32}", key)))):
        raise ValueError("Standards als neues Muster speichern. Kennung und Version prüfen.")
    if key is not None:
        head = (db.session.query(db.func.max(Revision.version))
                .filter(Revision.tenant == tenant, Revision.recipe_id == key).scalar())
        if version != head:
            raise Conflict()
    row = Revision(tenant=tenant, recipe_id=key or uuid.uuid4().hex, version=version + 1,
                   payload=payload, created=datetime.now(timezone.utc))
    item = row.as_item()
    db.session.add(row)
    try:
        # The composite primary key resolves races between competing writers.
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise Conflict() from exc
    return item
