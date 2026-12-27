# Entwicklungsfahrplan für die VECTOPLAN Library

> **Ausgangsstand vor der Umsetzung.** Die ursprünglichen Befunde bleiben hier zum Vergleich erhalten. [Aktueller Stand mit Tests und Grenzen](UMSETZUNG.md) · [Berechnete Urkalkulationen](URKALKULATION.md)

22. Dezember 2026 · Entscheidungsvorlage für den Serververbund

[Systemanalyse aller 18 Dienste](SYSTEMANALYSE.md) · [Prüfprotokoll und wiederholbare Vergleichsläufe](PRUEFPROTOKOLL.md)

## Die erste Entscheidung

**Zuerst die Übergabe einer Wand zuverlässig machen. Danach den Herstellerkatalog vervielfachen.** Der erste Testfall ist eine Außenwand mit 365 mm Dicke. Die Auswahl von Schlagmann S9, S9 Dryfix oder einer Holzbauweise muss in jedem Modul zum richtigen Bauteil führen. Beim Produktwechsel bleiben die geometrischen Abmessungen gleich. Die Rechenwerte, die Leistung und der Materialbedarf können sich ändern.

Im isolierten Vergleich meldeten CAD und Schall sieben gebundene S9-Außenwände. Aus den Mengenbeiträgen von Core ermittelte das LV zusammen 130,894 m². Bei aktivierten Hochbau-Musterpreisen schlug das LV dafür **116,88 €/m² aus der T8-Position von 2021** vor, mit **null Kostenzeilen** aus einem Produktrezept. In einem zweiten Fall erhielt sogar eine Holzbauwand denselben Vorschlag. Bei einer verkürzten Wand wich auch die Fläche ab. Diese Ergebnisse lassen sich [lokal wiederholen](PRUEFPROTOKOLL.md).

**Bis zur Korrektur** sollten bei automatisch erzeugten Wänden Material, Höhe, Dicke und Musterpreis vor der Übernahme kontrolliert werden. Für den Pilotversuch ein eigenes Entwurfs-LV verwenden und die historischen Musterpreise deaktivieren. So bleiben die vorhandenen Muster als Gliederung und Vergleich erhalten. Die Mengenprüfung bleibt erforderlich.

## 1 · Reihenfolge und Abnahme

| Schritt | Verantwortliche Dienste | Liefergegenstand | Abnahme vor dem nächsten Schritt |
|---|---|---|---|
| **0 · Fehler absichern** | Automatic Plan, CAD, Core, LV, Schall | Die Fälle A–G aus dem Prüfprotokoll als automatisierte Tests übernehmen. Öffnungsprüfung in der gemeinsamen Quelle sichern. Gültigkeit und Musterpreiswahl korrigieren. | `sync_clients.py --check` ist grün. Die 37,5-mm-Abweichung wird weiterhin erkannt. Kein T8-Preis für S9, Holz oder ungeklärte Wand. Abgelaufene Leistungen liefern in beiden Zuordnungswegen keinen Preisvorschlag. |
| **1 · Dasselbe Bauteil erkennen** | CAD, Automatic Plan, Core, Chunk, Editor | Gemeinsame Auswertung von Rollen, Höhe, Versatz, Dicke, Öffnungen und wirksamer Materialwahl. Auszug mit stabilem Bauteilbezug und getrennten Prüfhinweisen. | 10 × 2,40 m ergeben 24 m². Wandrollen liefern die richtige Dicke. Materialwechsel ändert das fachliche Profil. Ansichtswechsel und mehrfach platzierte Zellen verändern die Menge nicht. Nicht erfasste Körper erscheinen im Prüfbericht. |
| **2 · Systeme und Artikel versionieren** | Library, App, CAD | Verbindung von Herstellerartikel, technischer Ausführung, Beleg und Aufbauversion. Suche, fachliche Freigabe und Einzelzuordnung ergänzen. | Die vorhandenen sechs Wandsysteme sind ausdrücklich zugeordnet oder als ungeklärt markiert. S9 mit zwei Ausführungsverfahren ist unterscheidbar. Nichttragendes Pz-I bleibt von der tragenden Wahl ausgeschlossen. Alte Aufbauten lassen sich unverändert laden. |
| **3 · Einen Quadratmeter vollständig erklären** | Library, LV, QS, Filecloud | Produktgebundene Leistungen, Firmenpreisstand, Rechenweg je Kostenzeile, Vergleich vor Übernahme, Materialbedarf. | Der 27-m²-Referenzfall bleibt exakt reproduzierbar. Bei 1 m² S9 lässt sich vom EP bis zur Herstellerquelle und zur einzelnen Wand navigieren. Manuelle Änderungen bleiben erhalten. Preisfreie Ausgaben bleiben preisfrei. |
| **4 · Fachmodule gemeinsam abnehmen** | Statik, Energie, Schall, App | Dieselbe Systemrevision in allen Fachauszügen, Status je Fach, nachvollziehbare Übersteuerungen und Änderungsvergleich. | Ein Wechsel S9 → Dryfix ändert die richtigen Eingaben. Fehlende Anschlusswerte sperren die betroffene Schallaussage. Ein reiner Preiswechsel lässt die technische Berechnung unverändert. |
| **5 · Katalog skalieren** | Library, LV, Betrieb, Fachprüfer | Herstellerimport mit Vorschau, Dublettenprüfung, Quellenvergleich, Rücknahme, Suche und Lasttest. | Zweiter Hersteller ohne neuen Sonderfall im Solver. Derselbe Import erzeugt keine Duplikate. Alter Stand bleibt wiederholbar. Über 100 Treffer sind vollständig erreichbar. Große Kataloge werden je Projekt nur auszugsweise geladen. |
| **6 · Tragwerke aus Einzelteilen** | CAD, Automatic Plan, Core, Library, Statik, LV | Zuerst ein gerades Stabtragwerk, dann räumliche Träger und Knoten, anschließend gekrümmte Schalen und Gitterschalen. | Je Stufe eindeutige Bauteil- und Knotenliste, unabhängiger Vergleich, Mengenabgleich und dokumentierte Anwendungsgrenzen. Nicht unterstützte Systeme bleiben sichtbar offen. |

**Abhängigkeiten.** Die Redaktionsarbeit an Quellen und die Geometrieprototypen können sofort beginnen. Für die automatische Nutzung im Projekt müssen die Schritte 0–4 zusammen funktionieren. Für Schritt 6 lassen sich nach Schritt 1 stabile Stab- und Flächenkennungen entwickeln, während der Katalog wächst. Die Reihenfolge ist eine fachliche Empfehlung. Kalendertermine hängen von Teamgröße, vorhandenen Herstellerdaten und Prüfkapazität ab.

### Erster umsetzbarer Arbeitsschritt

1. **Gegen Überschreiben sichern.** Den Unterschied zwischen [gemeinsamer Grundrisslogik](../vectoplan-automatic-plan/shared/automatic_plan.js) und [CAD-Kopie](../vectoplan-cad/static/cad/automatic_plan.js) fachlich zusammenführen. Erst danach die [Clientkopien](../vectoplan-automatic-plan/tools/sync_clients.py) erzeugen. CAD, Editor und den [Schallauszug](../vectoplan-schall/src/extract.cjs) gemeinsam prüfen.
2. **Preisvorschläge begrenzen.** In [`routing.py`](../vectoplan-lv/src/library/routing.py) die geprüfte Quellleistung mitsamt Herkunft, Zeitraum und Rechenbasis behalten. Für eine automatische Bepreisung die Eignung des Systems positiv feststellen. Eine unbepreiste Mengenzuordnung zum Titel bleibt möglich. In [`template_defaults.py`](../vectoplan-lv/src/lvs/template_defaults.py) historische Produktpreise nur bei passender Identität zur Auswahl anbieten. Im Dialog Muster, Firmenpreis und manuelle Eingabe getrennt kennzeichnen.
3. **Wanddaten angleichen.** Die gemeinsamen Regeln aus `wallSpecs`, `hatchFor` und dem [Aufbauadapter](frontend/assembly-bindings.js) für einen versionierten Bauteilauszug aus dem gespeicherten Stand nutzen. Core prüft und liefert ihn über die [bestehende Mengenroute](../vectoplan-core/routes/construction.py). Den bisherigen [Python-Mengenweg](../vectoplan-core/src/construction/quantities.py) für Vergleichsläufe behalten. Materialschlüssel wie `wood` und `timber` über eine explizite Zuordnung normalisieren.
4. **Altbestand schützen.** Den Stand des Mengenauszugs in [`link.py`](../vectoplan-lv/src/library/link.py) gezielt fortschreiben. Alte und neue Beiträge je Objekt vergleichen, uneindeutige Zuordnungen anhalten. Freigegebene, gebuchte und manuell kalkulierte Positionen bleiben unverändert. Eine technische Neuberechnung darf die CAD-Revision nicht künstlich hochzählen.

## 2 · Welche Daten wohin gehören

| Objekt | Verantwortlich | Festzuhaltende Angaben |
|---|---|---|
| Familie und geometrische Variante | Library | Bestehende VPLIB-UID, Varianten-ID, Paketrevision, Abmessungen, Grenzen der Parametrik und Einheiten. |
| Hersteller und Handelsartikel | Library | Organisation, Werk, SKU, optionale GTIN, Artikelrevision, Lieferregion, Gebinde, Mindestmenge, Nachfolgeartikel und Gültigkeit. |
| Technisches System | Library | System-ID und Revision, zulässige Artikel und Zubehör, Verfahren, Füllung, Putz, Dicke, Rolle, Tragfunktion und Anwendungsbereich. Ein System kann mehrere Artikel benötigen. |
| Fachkennwert | Library mit Fachprüfung | Größe, Wertart, Einheit, Richtung, Bedingungen, Quelle mit Dokumentnummer, Ausgabe, Seite oder Tabelle, Geltungszeitraum, Prüfer und Status je Fach. |
| Projektaufbau | Library im Projektkontext | Bestehende Aufbau-ID und Version, geordnete Schichten und Seiten, Systemreferenzen, Belege lokaler Abweichungen. Tragkern, fertige Dicke und Schichten getrennt. |
| Bauteilinstanz | CAD / Editor, dauerhaft über Core bzw. Chunk | Stabile ID, Geschoss, Ursprung, Teil, Lage, Achse oder Fläche, Öffnungen, Anschlüsse, Aufbauversion und belegte Einzelabweichungen. |
| Leistungsrezept und Preisstand | Library im Kostenbereich | Leistung, Umfang je Schicht und Seite, Messregel, Kostenzeilen und Ressourcen. Preise je Lieferant, Werk, Region, Einheit, Zeitraum, Währung und Quelle separat versionieren. |
| Projektkalkulation und Ergebnis | LV bzw. jeweiliger Fachdienst | Verwendete Eingaben und Revisionen, Regelstand, Annahmen, Abweichungen, Ergebnis und offene Punkte. Fachhefte über die vorhandenen App-Wege sichern. |

**Beispiel für einen geplanten Mengenbeitrag.** Die Namen sind ein Vorschlag für eine additive Erweiterung. Die vertraulichen Kosten werden erst im berechtigten LV-Kontext aufgelöst.

```json
{
  "id": "plan/b/eg/wall2",
  "elementId": "wand-017",
  "role": "wall",
  "wallRole": "exterior",
  "material": "masonry",
  "bearing": true,
  "thickness": 0.365,
  "assembly": {"id": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "version": 1},
  "system": {"id": "schlagmann_s9_365", "revision": "2026-12-20.1"},
  "productRefs": [],
  "issues": ["Handelsartikel noch zuordnen"]
}
```

`thickness` bleibt hier wie heute im Core-Auszug in Metern. CAD und Katalog arbeiten bei der Dicke in Millimetern. Das Schema legt die Einheit je Feld verbindlich fest. `elementId` bleibt bei Umordnung bestehen. Bei Teilung oder Zusammenführung entstehen neue IDs mit Vorgängerbezug. `id` dient während der Migration als bisheriger Verweis. Ein leeres `productRefs` erlaubt einen technischen Ansatz, soweit er fachlich belegt ist. Eine automatische Bestellung bleibt gesperrt.

**Regeln für Änderungen.** Eine lokale Einzelzuordnung hat Vorrang vor einer Typzuordnung. Eine widersprüchliche Zuordnung erzeugt einen sichtbaren Konflikt. Beim Wechsel von Produkt, Aufbau oder Anschluss zeigt die App betroffene Wände, Positionen, Nachweise und QS-Freigaben vor Übernahme. Neue Herstellerdaten ändern bestehende Projekte nur nach bestätigtem Versionsvergleich. Bei zurückgezogenen Belegen bleibt die Historie lesbar und die erneute Verwendung prüfpflichtig.

**Status je Fach.** Für jeden Wert unterscheiden wir fehlend, Planungsannahme, belegt, für den Anwendungsfall geprüft und veraltet. Ein Produkt kann für die Mengenermittlung vollständig, für Statik ungeprüft und für Schall nur teilweise belegt sein. Eine gültige Produktzuordnung allein gibt kein Gebäude frei.

## 3 · Der erste Herstellervergleich

**Warum zwei S9-Ausführungen?** Der Hersteller weist bei 365 mm Dicke unterschiedliche Festigkeiten und Eigenlasten aus. Die Katalogbezeichnung muss das Verfahren ausdrücklich enthalten. Die heutige Library-Zeile entspricht in den verglichenen Werten der Dünnbettmörtel-Variante. Vor einer fachlichen Freigabe müssen Belegstand und Anwendungsbedingungen geprüft werden.

| Merkmal für 365 mm | [S9 mit V.Plus-Dünnbettmörtel](https://www.schlagmann.de/media/upload/service/download/Produktprogramm.pdf#page=30) | [S9 Dryfix](https://www.schlagmann.de/media/upload/service/datenblaetter/Dryfix/Dryfix-S9.pdf#page=1) |
|---|---:|---:|
| Ziegelbedarf | 16 St/m² | 16 St/m² |
| Mauerwerksdruckfestigkeit fₖ | 6,8 N/mm² | 5,3 N/mm² |
| Rechenwert der Eigenlast | 10,0 kN/m³ | 8,5 kN/m³ |
| Wärmeleitfähigkeit λ<sub>R</sub> | 0,09 W/(m·K) | 0,09 W/(m·K) |
| Schallkennwert Rw,Bau,ref | 52,2 dB | 52,2 dB |
| Listenpreis je 1.000 Stück laut [Herstellershop](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Au%C3%9Fenwandziegel/Perlitgef%C3%BCllte-POROTON%C2%AE-Planziegel-f%C3%BCr-Objektbau/POROTON%C2%AE-S9%C2%AE/c/AW_OB_S9) | 8.405,00 € | 8.573,00 € |
| Rechnerischer Listenanteil für 1 m² ohne Zugabe | 16 × 8.405 / 1.000 = **134,48 €** | 16 × 8.573 / 1.000 = **137,17 €** |

Der Unterschied beträgt gerundet 2,69 €/m² allein bei den Ziegeln. Die Shopwerte sind eine Momentaufnahme für den Rechentest. Liefergebiet, Steuern, Fracht, Gebinde, Rabatte und tatsächlich mitgeliefertes Zubehör vor Verwendung prüfen. Der Lieferumfang muss enthaltene Mörtel- bzw. Kleberanteile erkennbar machen, damit dieselbe Ressource nicht ein zweites Mal bepreist wird. Der historische T8-Preis bezieht sich auf eine andere Leistung und eignet sich nicht für diesen Materialvergleich.

**Erweiterung in Wellen**

- **Welle 1** verbindet die sechs bestehenden Wanddatensätze mit den belegbaren Artikeln. Dazu kommen S9 Dryfix als Gegenprobe und [S-Pz 240](https://www.schlagmann.de/produkte/s-pz) als Beispiel für die Abhängigkeit von der Betonfüllung. Für S-Pz den Füllbetonbedarf aus der Produktunterlage übernehmen. Das gesamte Wandvolumen wäre als Füllmenge falsch. Beton, Verfüllarbeit und Putz im Leistungsumfang einzeln abgrenzen.
- **Welle 2** ergänzt die T8-Muster des LV nach eindeutiger Zuordnung und einen zweiten Hersteller. Als Kandidat bietet sich [Erbersdobler](https://www.erbersdobler-ziegel.de/fileadmin/user_upload/downloads/datenblaetter/hlz_block_kleinformate_1.pdf) an, weil Statik bereits Referenzansätze dieses Herstellers enthält. Diese Annahmen bleiben bis zur Prüfung getrennt von freigegebenen Produkten. Danach Kalksandstein, Porenbeton, Mörtel, Putz und Dämmung.
- **Welle 3** ergänzt systemabhängiges Zubehör wie Stürze, Kästen, Anschlussdetails, Fenster und Türen sowie Holzprodukte, Stahlprofile und Verbindungsmittel. Priorität erhalten häufige Bauteile aus realen Projekten mit vielen offenen Prüffällen oder hohem Kostenanteil. Eine belastbare Rangfolge setzt eine Auswertung dieser Projekte voraus.

Pro Import zuerst Dokumentstand, Nutzbarkeit der Daten und Geltung erfassen. Rohdaten in einen Entwurf laden, Pflichtfelder und Einheiten prüfen, Änderungen gegenüber dem bisherigen Stand anzeigen, Konflikte fachlich klären und je Fach freigeben. Wiederholte Einlieferungen anhand Hersteller, Artikel, Ausführung und Quellenstand erkennen. Widersprüchliche Dokumente samt Fundstelle erhalten und bis zur Entscheidung von automatischen Nachweisen ausschließen.

## 4 · Urkalkulation mit sichtbarem Rechenweg

**Arbeitsziel im LV** · Beim Öffnen einer Position stehen über den Kostenzeilen Bauteile, Messregel, Rezept, Preisstand und Abweichung vom Basis-EP. Jede Zeile lässt sich bis zu Bezugsmenge, Verbrauch, Zugabe, Preisquelle, Rundung und Ergebnis aufklappen. Ein Klick auf den Bauteilbezug markiert das Geschoss und die Wand in CAD. Der vorhandene [Mengennachweis](../vectoplan-lv/static/lv/js/model.js), die [Produktwahl](../vectoplan-lv/static/lv/js/materials.js) und der [Kosteneditor](../vectoplan-lv/static/lv/js/workspace-v9-controlling.js) sind die Ausgangspunkte.

### Nachgerechneter Bestandstest mit fiktiven Sätzen

Der [Integrationstest](../../scripts/test_model_quantities.py) verwendet eine generische 240-mm-Wand. Die folgenden Beträge sind Testdaten und unabhängig vom S9-Listenvergleich.

| Ansatz | Berechnung | Je m² | Gesamt für 27 m² |
|---|---|---:|---:|
| Geometrie | 10 × 3 m − 2 × 1,50 m Öffnung = 27 m². Volumen 27 × 0,24 m = 6,48 m³. | | |
| Lohn | 0,5 h/m² × 50 €/h | 25,00 € | 675,00 € |
| Material | 0,24 m³/m² × 1,05 × 100 €/m³ | 25,20 € | 680,40 € |
| Gerät | 0,1 h/m² × 28 €/h | 2,80 € | 75,60 € |
| **Einzelkosten** | 13,5 h Lohn, 6,804 m³ Material inkl. Zugabe und 2,7 Gerätestunden | **53,00 €** | **1.431,00 €** |
| Manueller Basis-EP | Abweichung von +7 €/m² bewusst sichtbar halten | 60,00 € | 1.620,00 € |
| Baustellengemeinkosten | 162 € auf diese einzige Position verteilt | 6,00 € | 162,00 € |
| Weitere Zuschläge | 0 % AGK, 3 % Wagnis und 7 % Gewinn auf 66 €/m² | 6,60 € | 178,20 € |
| **Angebot netto** | (60 + 6) × 1,10 | **72,60 €** | **1.960,20 €** |

**Umsetzung für echte Produkte**

- Physische Nettofläche, vertragliche Abrechnungsmenge und Bestellmenge getrennt führen. Die gewählte Abzugsregel gehört zur Leistung. Sie kann von der geometrischen Öffnungsfläche abweichen. Stück- oder Palettenrundung erst auf der vereinbarten Bestellebene vornehmen.
- Je Kostenzeile den Ansatz aus physischer Bezugsmenge × Verbrauch × (1 + Zugabe) ÷ LV-Menge herleiten. Bei 0 LV-Menge keinen Quotienten bilden. Den Umfang für Kern, Füllung, Innenputz, Außenputz und Zubehör eindeutig festlegen. Schicht und Seite dürfen nur einmal angerechnet werden.
- Firmen-Einkaufspreis, Herstellerliste, historischer Musterpreis und manuell gesetzter EP behalten eigene Herkunft. Fehlender Preis bleibt offen. Ein explizit bestätigter Nullbetrag braucht eine Begründung wie „im Lieferumfang enthalten“. Der Bedarf muss auch ohne Preis auswertbar sein.
- Rechenweg strukturiert mit Rezeptzeilen-ID, Originaleinheit, Umrechnung, ungerundetem Zwischenwert, gespeicherter Rundung und lokalem Eingriff sichern. Heute rundet [LV](../vectoplan-lv/src/library/quantities.py) Gruppen auf drei und Ansätze auf vier Nachkommastellen. Summen mit [Angebotspreisen](../vectoplan-lv/README.md), PDF und GAEB X84 abgleichen. X83, preisfreie PDFs und QS dürfen keine vertraulichen Sätze erhalten.

## 5 · Wie sich die Bauwerke aus den Bildern abbilden lassen

**„Holz“ allein reicht für keines der gezeigten Tragwerke.** Die Materialwahl liefert mögliche Eigenschaften. Die Tragwirkung ergibt sich erst aus Geometrie, Querschnitt, Richtung, Verbindungen, Lagerung und Einwirkungen. Die sieben Bilder dienen als Anforderung an die Werkzeuge. Aus ihnen lassen sich weder der tatsächliche Lastabtrag noch geprüfte Querschnitte der Bauwerke ableiten.

### Heute erreichbarer Stand

[CAD](../vectoplan-cad/static/cad/js/studio_form.js) besitzt Volumenkörper, Geschossschnitte, Rundung, Schwung, Bauweise und Stützenraster. Die Funktion „Schwung“ stellt bei vorhandener Gebäudemasse die Bauweise auf Stahl. Diese Änderung sollte künftig als Vorschlag sichtbar sein und eine bestätigte Produktwahl nicht verändern. Im [Planungsadapter](../vectoplan-cad/static/cad/js/planning_geometry.js) gelangen verknüpfte Dachstäbe mit Querschnitten und Kontaktlinien zur Statik. Freiformkörper mit `mass` oder `mesh_mm` haben diesen Weg nicht allgemein.

[Statik](../vectoplan-statik/src/projects/building.py) kennt unter anderem C24, S235, Stahlbeton und Mauerwerk. Eine homogene C24-Ersatzwand ist ausdrücklich eine Vereinfachung. Es gibt [ebene Fachwerke](../vectoplan-statik/src/solvers/truss.py), [vertikalen Dachlastabtrag](../vectoplan-statik/src/solvers/roof_frame.py), [gekoppelte Kontakte](../vectoplan-statik/src/solvers/contact.py) und [ebene Wandschalen](../vectoplan-statik/src/solvers/wall_shell.py). Der reguläre [Projektweg](../vectoplan-statik/routes/statik.py) setzt das [Regelprofil](../vectoplan-statik/src/projects/rule_profile.py) mit gekoppelter vertikaler Vorbemessung ein. Das Profil heißt im [aktuellen Code](../vectoplan-statik/src/projects/action_sets.py) `VP-STR-DE-03`. Einzelne ältere Dokumente beschreiben frühere Stände. Daraus folgt noch keine allgemeine Berechnungsfähigkeit für räumliche Freiformtragwerke.

### Drei getrennte Modellierungsaufgaben

| Referenz aus den Bildern | CAD und Library | Statik und Fachplanung | LV und Fertigung |
|---|---|---|---|
| **1–2 · Holzgitterschale mit Stahlteilen** | Leitfläche, Kurvenscharen, gekrümmte Stabachsen, lokale Querschnittslage, Holzprodukt, Materialrichtung, Stahlteile, Knoten und Hülle als eigene Objekte. Kreuzung und tatsächlichen Anschluss unterscheiden. | Räumliche Stäbe, Versätze und nachgiebige Anschlüsse, seitliche Aussteifung, Lager, Stabilität und Bauzustände prüfen. Bei Holz unter anderem Nutzung, Feuchte, Lastdauer, Kriechen und Verbindungsmittel berücksichtigen. Membranwirkung nur bei eigens modellierter Kopplung. | Tatsächliche Bogenlängen und Holzvolumen, Zuschnitt, Bearbeitung, Verbindungsmittel, Stahlteile, Hüllfläche, Montage und Hilfsgerüste getrennt ermitteln. |
| **3–5 · Gewellte Decken- und Dachfläche mit Höfen** | Getrennte Mittelflächen, Höhenverlauf, Dicke in lokaler Normalenrichtung, Öffnungen mit geschlossenen Randkurven, Auflagerlinien und Randbauteile. | Platten- und Membranwirkung, Öffnungsränder, Auflager, Verformung und gegebenenfalls Bewehrung an einem geeigneten Schalenmodell prüfen. Thermische Hülle und beheizte Zonen separat abgrenzen. | Reale Oberfläche, Grundrissprojektion, Betonvolumen, Schalflächen, Bewehrung, Randlängen und Dachaufbau separat ausgeben. Öffnungen je Leistung behandeln. |
| **6–7 · Stahlhalle mit Fachwerken und Akustikhülle** | Profile, Stahlsorte, Orientierung, Verbände, Fachwerkgurte, Diagonalen, Rahmen, Anschlussbleche und Lager. Bewegliche Tore und akustische Trennelemente mit eigenen Zuständen. | Räumlicher Lastpfad, Freigaben an Stabenden, Stabilität, Anschlusssteifigkeit und relevante Laststellungen. Schall betrachtet Trennbauteile, Fugen und Nebenwege je Betriebszustand. | Profilgewicht nach Länge, Bleche, Schrauben, Schweißnähte, Oberflächenschutz, Brandschutz, Hebezeuge, Montage und Akustikbauteile getrennt. |

Fachliche Orientierung bieten die Übersichten der Europäischen Kommission zu [Grundlagen und Einwirkungen](https://eurocodes.jrc.ec.europa.eu/en-eurocodes/eurocodes-family?id=13), [Holzbau](https://eurocodes.jrc.ec.europa.eu/EN-Eurocodes/eurocode-5-design-timber-structures?page=1), [Stahlbau](https://eurocodes.jrc.ec.europa.eu/EN-Eurocodes/eurocode-3-design-steel-structures), [Betonbau](https://eurocodes.jrc.ec.europa.eu/EN-Eurocodes/eurocode-2-design-concrete-structures?id=132) und [Mauerwerk](https://eurocodes.jrc.ec.europa.eu/EN-Eurocodes/eurocode-6-design-masonry-structures?page=6). Normausgabe, nationales Anwendungsdokument, Zulassung und Gültigkeit müssen je Anwendungsfall fachlich bestätigt werden. Die Tabelle ist ein Entwicklungsumfang, keine Bemessung der abgebildeten Gebäude.

### Reihenfolge für die Tragwerkswerkzeuge

1. **Testfeld aus zwei Stützen und einem Träger.** CAD speichert Achsen, lokale Orientierung, Querschnitte, Knoten und Lager. Derselbe Träger als Holz- und Stahlvariante liefert getrennte Stücklisten und reproduzierbare Rechenwerte. Referenzvergleich für Eigengewicht, Reaktionen und Verformung. Fehlende Lager oder Anschlüsse müssen erkennbar sein.
2. **Ein Hallenfeld mit Verband und Fachwerk.** Stabenden, Gelenke, Versätze, Anschlusssteifigkeiten und Lastfälle explizit modellieren. Lose Kreuzung gegen verbundenen Knoten testen. Gleichgewicht, Mechanismen und Stabilität mit unabhängiger Referenzlösung vergleichen.
3. **Gekrümmter Einzelträger und kleines Holzgitternetz.** Physische Stäbe behalten ihre IDs, auch wenn der Solver sie unterteilt. Netzverfeinerung darf die bestellte Länge, Stückzahl und Zahl der Verbindungsmittel nicht ändern. Tragwirkung erst nach Prüfung der Verbindung und geometrischen Nichtlinearität bewerten.
4. **Schalenfeld mit Öffnung.** Erst ebene Platte, dann einfache Krümmung und schließlich doppelte Krümmung. Netzkonvergenz, Randbedingungen, Öffnungsabzüge, Gleichgewicht und Vergleich mit einem unabhängigen Modell dokumentieren. Erst danach hybride Gesamtmodelle koppeln.

**Dauerhafte Trennung der Geometrien.** CAD und Core bewahren den bearbeitbaren physischen Körper. Statik leitet daraus ein Analysemodell mit eigenen Knoten und Elementen ab. LV misst die physischen Teile nach Leistungsregel. Die Darstellung darf vereinfacht werden. Die Zuordnung zwischen physischem Bauteil, Rechenelementen, Ergebnis und LV-Beitrag muss in beide Richtungen erhalten bleiben.

## 6 · Betrieb und Freigabe

**Architekturentscheidung** · Die vorhandenen Dienste zunächst beibehalten. In der Library die Bereiche Produktdaten, technische Freigaben und Preisbücher sauber trennen. Core liefert Instanzen und Mengengrundlagen. Die Fachmodule verantworten ihre Verfahren. Ein weiterer Microservice würde den jetzt nachgewiesenen Informationsverlust an den bestehenden Übergaben allein nicht beheben.

- **Lesen** · Produktsuche mit stabiler Seitennavigation und Filtern. Ein gesammelter Abruf je Fach und Projektstand löst die benötigten Systemrevisionen auf. Kleine, unveränderliche Fachauszüge lokal zwischenspeichern. Keine Anfrage pro Wand, Kostenzeile oder FE-Element.
- **Änderungen** · Preisänderung betrifft LV. Änderungen an λ betreffen Energie. Änderungen an Wichte oder Festigkeit betreffen Statik und gegebenenfalls davon abhängige Schallwerte. Eine Öffnung betrifft die Messung sowie angrenzende Fachmodelle. Bei unklaren Abhängigkeiten vollständig neu rechnen. Vorherigen Stand bis zum erfolgreichen Abschluss behalten.
- **Lastprobe** · Als Testgrößen 1.000, 10.000 und 100.000 Artikel sowie 100, 1.000 und 10.000 Bauteile verwenden. Suchdauer und Rechenzeit am 95. Perzentil, Antwortgröße, Zahl der Dienstaufrufe und Speicherbedarf pro Modelllauf erfassen. Gleiche Anzahl unterschiedlicher Produktrevisionen soll unabhängig von der Anzahl ihrer Instanzen gleich viele Abrufgruppen erzeugen. Grenzwerte nach der ersten Messung festlegen.
- **Migration** · Bestehende IDs und Aufbauschnappschüsse erhalten. Nur eindeutige belegte Paarungen automatisch verbinden. Für alle anderen eine Prüfliste mit bisherigen Eingaben, möglichen Zuordnungen und Auswirkungen erzeugen. Alte und neue Berechnung zuerst lesend vergleichen. Bei unerwarteten Differenzen die neue Übernahme abschalten, historische Dokumente und manuelle Eingaben belassen.
- **Freigabe** · Erst einen Entwurf, anschließend ein zweites Projekt mit anderem Kostenbereich und identischem Produkt prüfen. Ohne Zugriffsrecht keine Preisweitergabe. Zwei gleichzeitige Bearbeitungen, fehlender Beleg, abgelaufener Satz, Versionswechsel, Dienstausfall und Rückkehr zur vorherigen Version gehören in die Abnahme.

**Erstes Etappenziel** · Im CAD lässt sich eine Wand auswählen. In allen vier Fachmodulen ist erkennbar, welche Ausführung tatsächlich verwendet wird, welcher Wert aus welcher Quelle stammt und was noch fehlt. Im LV führt der Weg vom Angebotspreis bis zur Menge jeder Ressource. Eine Änderung ist vor der Übernahme vergleichbar und der vorherige Stand bleibt reproduzierbar.
