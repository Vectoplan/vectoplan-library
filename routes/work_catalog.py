"""Private cost books. Material references remain independent of purchase prices."""

import hmac
import json
import os
import re
from datetime import date, datetime, timezone
from decimal import Decimal
from functools import lru_cache
from pathlib import Path

from extensions import db
from flask import Blueprint, abort, jsonify, request
from sqlalchemy.exc import IntegrityError

work_catalog = Blueprint("work_catalog", __name__)
UNITS = {
    "area": "m²",
    "gross": "m²",
    "volume": "m³",
    "length": "m",
    "count": "St",
    "deduction": "m²",
    "contract": "m²",
}


class WorkCatalogRevision(db.Model):
    __tablename__ = "work_catalog_revisions"
    tenant = db.Column(db.String(64), primary_key=True)
    revision = db.Column(db.Integer, primary_key=True)
    works = db.Column(db.JSON, nullable=False)
    created = db.Column(db.DateTime(timezone=True), nullable=False)


@lru_cache(maxsize=1)
def lv_targets():
    """Ordered LV defaults. Cost groups remain independent of bill numbers."""
    return json.loads(Path(__file__).with_name("lv_targets.json").read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def variants():
    base = Path(__file__).resolve().parents[1] / "standard_library" / "v1"
    if not (base / "catalog.json").is_file():
        return []

    def read(path):
        return json.loads(path.read_text(encoding="utf-8-sig"))

    result = []
    for family in read(base / "catalog.json")["families"]:
        folder = base / "packages" / family["source_path"]
        for path in sorted((folder / "variants").glob("*.json")):
            item = read(path)
            if not isinstance(item, dict) or not item.get("variant_id"):
                continue
            vals = item.get("definition_values") or {}
            result.append(
                dict(
                    uid=family["vplib_uid"],
                    family=family["family_id"],
                    variant=item["variant_id"],
                    name=family["name"] + " · " + item["label"],
                    material=vals.get("material.type"),
                    thickness=vals.get("dimensions.thickness_mm"),
                    lvTarget=vals.get("lv.target") or lv_targets()["families"].get(family["family_id"]),
                )
            )
    return result


def derived_works():
    """Unpriced model items. A tenant's own entries always take precedence."""
    catalog = lv_targets()
    for rule in catalog["rules"]:
        if "measure" not in rule:
            continue
        role, basis = rule["role"], rule["measure"]
        kinds = catalog["finishes"] if role == "floor_finish" else {"": rule["name"]}
        for material, name in kinds.items():
            yield clean(dict(
                id=f"model-{role}" + ("-" + material if material else ""),
                name=name, role=role, phase="new", measure=basis, material=material,
                lvTarget=rule["title"], text=rule["description"],
                lines=[dict(id="material", component_type="material", description=name,
                            basis=basis, unit=UNITS[basis], quantity_per_unit="1")],
            ))


def seed():
    # Unpriced until reviewed by the account owner. No fictional rates in offers.
    return [
        dict(
            id="mauerwerk-" + v["variant"],
            lvTarget="06",
            name=v["name"] + " herstellen",
            role="wall",
            phase="new",
            uid=v["uid"],
            variant=v["variant"],
            material=v["material"],
            thickness=v["thickness"],
            measure="area",
            side="",
            trade="Mauerarbeiten",
            group="",
            date="",
            source="",
            text="",
            lines=[
                dict(
                    id="labor",
                    component_type="labor",
                    description="Mauern",
                    unit="h",
                    quantity_per_unit=None,
                    unit_cost=None,
                    basis="area",
                ),
                dict(
                    id="brick",
                    component_type="material",
                    description="Mauerwerk",
                    unit="m³",
                    quantity_per_unit="1",
                    unit_cost=None,
                    basis="volume",
                ),
            ],
        )
        for v in variants()
        if v["family"].endswith(".mauerwerkswand")
    ] + list(derived_works())


def clean(raw):
    def text(key, obj=raw, size=240):
        val = str(obj.get(key) or "").strip()
        if len(val) > size:
            raise ValueError(key)
        return val

    def number(x):
        if x is None or x == "":
            return None
        n = Decimal(str(x).replace(",", "."))
        if not n.is_finite() or not 0 <= n <= 1000000000 or n.as_tuple().exponent < -6:
            raise ValueError("number")
        return str(n)

    work = {
        k: text(k)
        for k in (
            "id",
            "name",
            "uid",
            "variant",
            "material",
            "role",
            "phase",
            "side",
            "trade",
            "group",
            "date",
            "source",
            "measure",
            "until",
            "scope",
            "layer",
            "libraryRevision",
            "lvTarget",
        )
    }
    if work["lvTarget"] and not re.fullmatch(r"[0-9]{2}(?:\.[0-9]{3,4})?", work["lvTarget"]):
        raise ValueError("lvTarget")
    work["text"] = text("text", size=50000)
    work["currency"] = "EUR"
    work["thickness"] = number(raw.get("thickness"))
    work["cutoff"] = number(raw.get("cutoff")) or "0"
    if (
        not re.fullmatch(r"[a-zA-Z0-9._-]{1,80}", work["id"])
        or not work["name"]
        or not work["role"]
    ):
        raise ValueError("work")
    if work["measure"] not in UNITS or work["phase"] not in ("new", "demolition", "existing"):
        raise ValueError("measure")
    if len(work["material"]) > 128 or bool(work["uid"]) != bool(work["variant"]):
        raise ValueError("identity")
    if work["side"] not in ("", "inside", "outside"):
        raise ValueError("side")
    for key in ("date", "until"):
        if work[key]:
            date.fromisoformat(work[key])
    if work["until"] and work["date"] > work["until"]:
        raise ValueError("period")
    lines = []
    for entry in raw["lines"]:
        row = {
            k: text(k, entry)
            for k in ("component_type", "id", "description", "unit", "basis", "resource")
        }
        if row["component_type"] == "material" and entry.get("material_details"):
            details = entry["material_details"]
            fields = ("product_uid", "manufacturer_id", "manufacturer", "product", "sku", "trade", "wiki")
            row["material_details"] = {
                k: text(k, details, 500 if k == "wiki" else 255) for k in fields if details.get(k)
            }
            if details.get("product_uid") and not all(row["material_details"].get(k)
                                                       for k in ("product", "manufacturer_id", "manufacturer")):
                raise ValueError("product")
        for field in ("rate_source", "rate_date", "rate_until"):
            row[field] = text(field, entry)
            if row[field] and field != "rate_source":
                date.fromisoformat(row[field])
        for field in ("quantity_per_unit", "unit_cost", "waste", "layer_mm"):
            row[field] = number(entry.get(field))
        if (
            row["component_type"]
            not in ("labor", "material", "equipment", "subcontractor", "other")
            or row["basis"] not in (*UNITS, "unit", "layer")
            or not row["unit"]
            or len(row["unit"]) > 32
            or len(row["resource"]) > 128
            or not row["description"]
            or not re.fullmatch("[a-zA-Z0-9._-]{1,80}", row["id"])
            or row["basis"] == "layer"
            and not Decimal(row["layer_mm"] or 0)
        ):
            raise ValueError("line")
        lines.append(row)
    if not 1 <= len(lines) <= 250 or len({l["id"] for l in lines}) != len(lines):
        raise ValueError("lines")
    work["lines"] = lines
    return work


def update_resource_rates(works, work):
    # Only propagate an explicitly confirmed article rate with the same unit and type.
    def key(line):
        d = line.get("material_details") or {}
        return (line.get("resource"), line["unit"], line["component_type"],
                d.get("product_uid"), d.get("manufacturer"), d.get("product"), d.get("sku"))

    rates = {}
    for line in work["lines"]:
        if line.get("resource") and line.get("unit_cost") is not None:
            rate = line["unit_cost"]
            if Decimal(rates.setdefault(key(line), rate)) != Decimal(rate):
                abort(422, "Widersprüchliche Artikelsätze")
    for prior in works:
        for line in prior["lines"]:
            if key(line) in rates and rates[key(line)] != line["unit_cost"]:
                line["unit_cost"] = rates[key(line)]
                line["rate_source"] = work["source"]
                line["rate_date"] = work["date"]
                line["rate_until"] = work["until"]
                prior["revision"] = work["revision"]


@work_catalog.get("/api/v1/material-products")
def material_products():
    """Only share released identities, without private prices or author details."""
    from models.creative_library import CreativeLibraryProductVariant as Product
    from models.manufacturer_registry import ManufacturerOrganization as Manufacturer
    from sqlalchemy import or_
    key = os.environ.get("VECTOPLAN_MODEL_KEY")
    qs = os.getenv("VECTOPLAN_QS_SECRET", "")
    if not ((key and hmac.compare_digest(key, request.headers.get("X-Service-API-Key", "")))
            or (len(qs) >= 32 and hmac.compare_digest(qs, request.headers.get("X-QS-Key", "")))):
        abort(403)
    q = db.session.query(Product, Manufacturer).join(
        Manufacturer, Product.manufacturer_org_id == Manufacturer.uid
    ).filter(Product.active.is_(True), Product.visible.is_(True),
             Product.status.in_(("published", "approved")), Manufacturer.active.is_(True))
    if uid := request.args.get("uid"):
        q = q.filter(Product.uid == uid)
    term = (request.args.get("q") or "").strip()[:100]
    if term:
        q = q.filter(or_(*(field.icontains(term, autoescape=True) for field in
                           (Product.product_name, Product.sku, Product.brand, Manufacturer.name))))
    rows = q.order_by(Manufacturer.name, Product.product_name, Product.uid).limit(101).all()
    return jsonify(more=len(rows) > 100, items=[
        dict(product_uid=p.uid, product=p.product_name, manufacturer_id=m.uid,
             manufacturer=m.name, sku=p.sku, wiki=str((p.metadata_json or {}).get("wiki_path") or "")[:500])
        for p, m in rows[:100]
    ])


@work_catalog.route("/api/v1/cost-books/<tenant>", methods=["GET", "PUT"])
def book(tenant):
    key = os.environ.get("VECTOPLAN_MODEL_KEY")
    if not key or not hmac.compare_digest(key, request.headers.get("X-Service-API-Key", "")):
        abort(403)
    if not re.fullmatch("[0-9a-f]{64}", tenant):
        abort(404)
    q = WorkCatalogRevision.query.filter_by(tenant=tenant)
    if request.method == "GET" and "revision" in request.args:
        n = request.args.get("revision", type=int)
        if n is None or n < 0 or n > 2147483647:
            abort(400)
        q = q.filter_by(revision=n)
        if n and not q.first():
            abort(404)
    latest = q.order_by(WorkCatalogRevision.revision.desc()).first()
    rev = latest.revision if latest else 0
    works = latest.works if latest else seed()
    if latest and "revision" not in request.args:
        existing = {w["id"] for w in works}
        works = works + [w for w in derived_works() if w["id"] not in existing]
    if request.method == "PUT":
        payload = request.get_json()
        if not isinstance(payload, dict):
            abort(400)
        if payload.get("revision") != rev:
            abort(409)
        try:
            work = clean(payload["work"])
        except (KeyError, AttributeError, ArithmeticError, ValueError, TypeError):
            abort(422)
        work["revision"] = rev + 1
        from copy import deepcopy

        works = [deepcopy(w) for w in works if w["id"] != work["id"]]
        if payload.get("updateRates") is True:
            update_resource_rates(works, work)
        works.append(work)
        rev += 1
        db.session.add(
            WorkCatalogRevision(
                tenant=tenant, revision=rev, works=works, created=datetime.now(timezone.utc)
            )
        )
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            abort(409)
    return jsonify(revision=rev, works=works, variants=variants(), units=UNITS, lvTargets=lv_targets())
