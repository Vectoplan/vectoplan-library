"""Private, reproducible cost proposals. Historic company EPs are never inputs."""
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from functools import lru_cache

from .acoustic_materials import acoustic_catalog
from .assemblies import DESIGN, product_revision

DATA = Path(__file__).resolve().parents[1] / "definitions/data"
ASSUMED = "Schätzung · vor Angebot mit Firmenwerten prüfen"


def read(name):
    return json.loads((DATA / (name+".v1.json")).read_text(encoding="utf-8"), parse_float=Decimal)


def rounded(x):
    return x.quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)


def direct_cost(work):
    """EKT for one nominal unit with matching physical and invoiced quantities."""
    total = Decimal(0)
    for line in work["lines"]:
        if (line["basis"] not in ("unit", work["measure"]) or line.get("unit_cost") is None
                or line.get("quantity_per_unit") is None):
            return None
        factor = Decimal(line["quantity_per_unit"]) * (1 + Decimal(line.get("waste") or 0) / 100)
        total += rounded(factor) * rounded(Decimal(line["unit_cost"]))
    return str(rounded(total))


def make_line(key, kind, description, amount, unit, price, waste=0, **extra):
    return dict(id=key, component_type=kind, description=description, quantity_per_unit=str(amount),
                unit=unit, unit_cost=str(price), waste=str(waste), basis="unit",
                rate_source=ASSUMED, **extra)


def masonry_works(data, systems):
    defaults = data["assumptions"]
    for key, spec in data["systems"].items():
        product = systems[key]
        rev = product_revision(product)
        maker = spec["maker"]
        method = spec["method"]
        name = product["name"]
        if method not in name:
            name += " · " + method
        details = dict(manufacturer=data["manufacturers"][maker], manufacturer_id="vplib:"+maker,
                       product_uid="vplib:"+key, product=name, trade="Mauerarbeiten",
                       system_id=key, product_revision=rev, procedure=method)
        if product.get("sku"):
            details["sku"] = product["sku"]
        if spec.get("pack"):
            details["pack_size"] = str(spec["pack"])
        low, high = map(Decimal, spec["workHours"])
        time = (low+high)/2
        labor = make_line("labor", "labor", "Mauern" + (" inkl. Verfüllen" if "fillLitres" in spec else ""),
                          time, "h", defaults["hour"], factor_source=f"Hersteller {low}–{high} h/m² · Mittelwert")
        cost = Decimal(spec["price1000"])/1000 if "price1000" in spec else spec["assumedEach"]
        brick = make_line("brick", "material", name, spec["pieces"], "St", cost, defaults["wastePercent"],
                          resource=details["product_uid"], material_details=details,
                          factor_source="Stück je m² laut Datenblatt · Bruchzuschlag geschätzt")
        if "price1000" in spec:
            brick.update(rate_source=data["sources"][spec["source"]], rate_date=data["date"],
                         rate_note=f'Herstellerliste {spec["price1000"]} EUR / 1000 St · Fracht und Konditionen offen')
        lines = [labor, brick]
        if "fillLitres" in spec:
            concrete = method != "M5"
            lines.append(make_line("fill", "material", "Füllbeton C20/25" if concrete else "Verfüllmörtel M5",
                                   Decimal(spec["fillLitres"])/1000, "m³",
                                   defaults["concreteM3" if concrete else "mortarM3"],
                                   factor_source=f'{spec["fillLitres"]} Liter/m² laut Hersteller ÷ 1000'))
        if "mortarPerM3" in spec:
            factor = spec["mortarPerM3"] * product["width_mm"]/1000
            lines.append(make_line("mortar", "material", "Normalmörtel NM IIa", factor, "m³",
                                   defaults["mortarM3"], factor_source=f'{spec["mortarPerM3"]} m³/m³ × {product["width_mm"]} mm ÷ 1000'))
        lines.append(make_line("equipment", "equipment", "Steinsäge und Kleingeräte",
                               defaults["equipmentHours"], "h", defaults["equipmentRate"]))
        for line in lines:
            line["basis"] = "area"
        scope = ("Mörtel gesondert kalkuliert" if maker=="erbersdobler" else
                 "Kleber im Lieferumfang" if method=="Dryfix" else "Dünnbettmörtel im Lieferumfang")
        yield dict(id="wall-"+key, name=name, role="wall", material=product["family"],
                   phase="new", thickness=product["width_mm"], scope="wall-core", measure="area",
                   lvTarget="06", sampleCode=spec.get("sample",""), systemId=key, productRevision=rev,
                   productUid=details["product_uid"], designRevision=DESIGN["revision"] if key in DESIGN["masonry"] else "",
                   wallRole=product.get("role",""), nonBearing=bool(product.get("nonBearing")),
                   trade="Mauerarbeiten", priceStatus="estimate", edition=data["edition"],
                   date=data["date"], source=product["source"], lines=lines,
                   text=f"{name} herstellen. {scope}. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen.")


@lru_cache(maxsize=1)
def proposals():
    masonry = read("masonry_costs")
    template = read("hochbau_costs")
    systems = {s["id"]: s for s in acoustic_catalog()["systems"]}
    result = list(masonry_works(masonry, systems))
    assigned = {w["sampleCode"]: w for w in result if w.get("sampleCode")}
    for code, item in template["positions"].items():
        if "system" in item:
            if assigned[code]["systemId"] != item["system"]:
                raise ValueError("Muster und Produkt passen nicht zusammen")
            continue
        lines = [make_line("line-"+str(i), *line) for i, line in enumerate(item["lines"], 1)]
        result.append(dict(id="hochbau-"+code, name=item["name"], role="template", phase="new",
                           measure={"m²":"area","m³":"volume","St":"count","psch":"lump","Wo":"week",
                                    "m":"length"}[item["unit"]], scope=code, lvTarget=code[:2],
                           sampleCode=code, priceStatus="estimate", edition=template["edition"],
                           source="VECTOPLAN · Ansatz Hochbau · Schätzung", date=masonry["date"], lines=lines))
    return result
