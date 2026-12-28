"""Generate the private Library cost schedule without reading a tenant or a project."""
import sys
from decimal import Decimal
from pathlib import Path

LIB=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(LIB))

from routes.work_catalog import estimate_works, UNITS
from src.library.services.estimates import rounded


def number(value):
    return format(Decimal(value).normalize(),"f").replace(".",",")


def amount(value):
    return format(rounded(Decimal(value)), "f").replace(".",",")


def render():
    works=sorted(estimate_works(),key=lambda w:(w["sampleCode"] or "ZZ",w["name"]))
    rows=[
        "# Urkalkulation · Hochbau und Mauerwerk",
        "",
        "**Preisstand "+works[0]["date"]+" · Schätzung vor Gemeinkosten und Zuschlägen.** "
        "Die Firmenmusterpreise gehen an keiner Stelle in die Berechnung ein. "
        "Alle Beträge in Euro je Leistungseinheit. Die Spalte EKT enthält die Summe der Einzelkosten.",
        "",
        f'{len(works)} Leistungen · {sum(bool(w["sampleCode"]) for w in works)} Hochbaupositionen · '
        f'{sum(len(w["lines"]) for w in works)} Kostenzeilen. '
        "Positionen mit Produktbezug sind einmal gezählt. Zusätzliche Systeme stehen am Ende. "
        "Die laufende Nummer im Projekt kann abweichen.",
        "",
        "Bezugsmenge und Abrechnungsmenge sind hier je eine Einheit. Im LV können beide abweichen. "
        "Der Verbrauch inklusive Zugabe und der Satz werden vor der Multiplikation auf vier Stellen gerundet. "
        "Die Zeilenergebnisse fließen vor der Anzeigerundung in die Summe ein.",
        "",
        "Sätze ohne Preislink sind eigene Planungsannahmen. Bei verlinkten Listenpreisen sind "
        "Steuerbasis, Einkaufskonditionen, Lieferumfang, Fracht, Gebinde und Gültigkeit vor Verwendung zu klären. "
        "Angebote und manuelle Projekteingaben werden hier nicht abgebildet.",
        "",
        "[Bedienung und Grenzen](UMSETZUNG.md) · [Berechnung](src/library/services/estimates.py) · "
        "[Ansätze Hochbau](src/library/definitions/data/hochbau_costs.v1.json) · "
        "[Ansätze Mauerwerk](src/library/definitions/data/masonry_costs.v1.json)",
        "",
        "| Muster | Leistung | Einheit | EKT |",
        "|---|---|---|---:|",
    ]
    detail=[]
    labels=dict(labor="Lohn",material="Material",equipment="Gerät",other="Sonstiges",subcontractor="Nachunternehmer")
    for w in works:
        unit=UNITS[w["measure"]]
        index=w["sampleCode"] or "–"
        ref=w["id"].lower().replace(".","-")
        cost=amount(w["directCost"])
        rows.append(f'| {index} | [{w["name"]}](#{ref}) | {unit} | {cost} |')
        detail.extend(["", f'<a id="{ref}"></a>', "",f'### {index} · {w["name"]} · {cost} €/{unit}',""])
        if w["systemId"]:
            detail.extend([w["text"]+f' [Technische Quelle]({w["source"]}) · Stand `{w["productRevision"]}`',""])
        detail.extend(["| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |",
                       "|---|---|---:|---:|---:|---|"])
        for l in w["lines"]:
            q=Decimal(l["quantity_per_unit"])
            waste=Decimal(l["waste"] or 0)
            f=rounded(q*(1+waste/100))
            rate=rounded(Decimal(l["unit_cost"]))
            expr=number(q)+(f' × (1 + {number(waste)} %) = {number(f)}' if waste else "")+" "+l["unit"]
            link=l["rate_source"]
            basis=f'[Liste]({link})' if link.startswith("https://") else "Annahme"
            detail.append(f'| {labels[l["component_type"]]} | {l["description"]} | {expr} | '
                          f'{number(rate)} €/{l["unit"]} | {amount(f*rate)} € | {basis} |')
        for l in w["lines"]:
            evidence=" · ".join(filter(None,[l["factor_source"], l["rate_note"]]))
            if evidence:
                detail.extend(["",f'**{l["description"]}** · {evidence}'])
    return "\n".join(rows+detail)+"\n"


if __name__=="__main__":
    path=LIB/"URKALKULATION.md"
    content=render()
    if "--check" in sys.argv:
        if path.read_text(encoding="utf-8")!=content:
            raise SystemExit("Urkalkulation neu erzeugen")
    else:
        path.write_text(content, encoding="utf-8")
    print(path.name,len(content),"Zeichen")
