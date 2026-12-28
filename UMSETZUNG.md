# Library und LV · Arbeitsstand vom 22. Dezember 2026

**[Alle 128 Urkalkulationen öffnen](URKALKULATION.md)** · [Hochbauansätze](src/library/definitions/data/hochbau_costs.v1.json) · [Mauerwerk und Quellen](src/library/definitions/data/masonry_costs.v1.json) · [Ursprünglicher Fahrplan](ENTWICKLUNGSFAHRPLAN.md)

Die historischen Firmenpreise sind Vergleichswerte ohne überlieferte Kostenzeilen. Die neue Kalkulation baut jede Position aus Verbrauch und Kostensätzen auf. Die ursprünglichen Firmen-EP vom 27.05.2021 stehen im [LV-Muster](../vectoplan-lv/src/lvs/templates/hochbau-neubau.json). Die [Library-Berechnung](src/library/services/estimates.py) liest diese Datei nicht. Der Vergleich in LV zeigt, wie weit beide Beträge auseinanderliegen. Er lässt keinen Rückschluss auf die damalige Marge zu.

| Umfang | Ergebnis |
|---|---|
| Hochbau · Neubau | Alle 113 Musterpositionen haben 341 Kostenzeilen. Vier der Positionen sind mit konkreten Wandsystemen verbunden. |
| Mauerwerk | 15 Ausführungen von Schlagmann und vier von Erbersdobler. 14 Ziegelsätze aus Herstellerlisten. Fünf geschätzte Ziegelsätze für Pz-I und Erbersdobler. |
| Gesamt | 113 + 19 − 4 = **128 Leistungen mit 394 Kostenzeilen**. Der Katalog enthält auch Alternativen. Eine Addition aller EKT wäre keine Projektkalkulation. |
| Speicherung | Versionierte Eingabedateien, daraus erzeugte [Preistabelle](URKALKULATION.md), private Preisbuchrevisionen in der Library beim Speichern, eigene Kopie der übernommenen Kostenzeilen in LV. |

## So arbeitet man damit

1. **Neuer Entwurf.** Das LV über das Projekt in der App öffnen. „Hochbau · Neubau“ wählen und „Alle Musterpositionen und Hinweise übernehmen“ aktivieren. „Library · Urkalkulation als Schätzung, EP offen“ füllt die Ansätze. „Library · geschätzte Einzelkosten als Basis-EP“ setzt zusätzlich den Basispreis. Es gibt auch die Auswahl ohne Preise sowie die historischen Muster-EP. Ohne Kostenberechtigung stehen die privaten Library-Ansätze nicht bereit.
2. **Bestehender Entwurf.** Eine Position doppelklicken. Unter „Urkalkulation“ die „Library-Ansätze“ öffnen. Mit Verwaltungsrecht „Offene Musterpositionen prüfen“ wählen, Positionen, EKT und bisherige EP vergleichen und die Ergänzung bestätigen. Der berechtigte Server liest den Stand vor dem Schreiben erneut. Der Sammellauf behält EP und Mengen. Geänderte Texte, vorhandene Kostenzeilen, Modellbindungen, Anfragen und Buchungen sind geschützt. Bei alten Entwürfen ohne Musterbezug oder einem freien LV einzeln zuordnen. Eine Einzelauswahl befüllt den Editor. Bestehende Kalkulationen werden geschützt.
3. **Rechenweg.** In den Preisbuchzeilen „Rechenweg und Quelle“ öffnen. In der Position zeigt „Ansatz und Quelle · ursprüngliche Kalkulation“ den Stand zum Zeitpunkt der Übernahme. Die bearbeitbaren Felder zeigen die heutigen Projektansätze. Der Unterschied zwischen Basis-EP und EKT bleibt sichtbar. Ein Basis-EP aus EKT enthält noch keine Zuschläge aus der Angebotsplanung.
4. **Firmenkonditionen.** In „Library-Ansätze“ Verbrauch, Zugabe oder Satz ändern, einen Beleg angeben und „Im Firmenpreisbuch speichern“ bestätigen. Das erzeugt eine neue Revision im eigenen Kostenbereich. Über „Früheren Preisstand vergleichen“ lassen sich noch gültige Ansätze desselben technischen Produkts als weitere Revision zurückholen. Die zwischenzeitlichen Revisionen bleiben lesbar. Ein Wechsel des Herstellerartikels im Materialeditor leert nach Bestätigung den bisherigen produktspezifischen Verbrauch und Satz. Andere Kostenzeilen der Leistung separat prüfen.
5. **Wand aus CAD.** Im Aufbaueditor Typ oder einzelne Wand wählen, passendes System auswählen, Aufbau speichern und in CAD übernehmen. Modell speichern. Im LV „Modellmengen übernehmen“ öffnen, Mengen, Ziel und Rechenweg prüfen. Einen geänderten Preisstand bewusst abrufen. Über den Mengennachweis sind die zugehörigen Bauteile erreichbar. Für eine Einzelwand hebt „Zuordnung lösen“ deren Abweichung auf. Eine erneute Übernahme für den gesamten Typ schließt die passenden Einzelwände ein.
6. **Bestellbedarf.** Der Materialbedarf trennt Artikel, Ausführung und Produktstand. Die ungerundete Summe ist die Grundlage für den Bestellvorschlag. Stückzahlen werden je Gruppe aufgerundet, bei bekannter Packgröße auf volle Gebinde. Beim Beispiel von 27 m² ergeben 16,48 St/m² genau 444,96 Stück, also 445 einzelne Stück ohne hinterlegte Gebindegröße. Offene Mengen bleiben sichtbar.

### Wie 1 m² Wand berechnet wird

Für das Beispiel gilt die gleiche physische und abrechenbare Fläche. [S9 V.Plus](https://www.schlagmann.de/media/upload/service/datenblaetter/Planziegel-aussen/S9.pdf) und [S9 Dryfix](https://www.schlagmann.de/media/upload/service/datenblaetter/Dryfix/Dryfix-S9.pdf) haben jeweils 365 mm Dicke. Grundlage für die Steinpreise ist die [Herstellerliste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Au%C3%9Fenwandziegel/Perlitgef%C3%BCllte-POROTON%C2%AE-Planziegel-f%C3%BCr-Objektbau/POROTON%C2%AE-S9%C2%AE/c/AW_OB_S9). Als Lohnzeit ist die Mitte der jeweils angegebenen Spanne angesetzt.

| Ansatz | S9 V.Plus | S9 Dryfix |
|---|---:|---:|
| Material mit 3 % Zugabe | 16 × 1,03 × 8,405 € = 138,5144 € | 16 × 1,03 × 8,573 € = 141,2830 € |
| Lohn | 0,60 h × 52 € = 31,2000 € | 0,55 h × 52 € = 28,6000 € |
| Gerät | 0,08 h × 28 € = 2,2400 € | 0,08 h × 28 € = 2,2400 € |
| **EKT je m²** | **171,9544 €** | **172,1230 €** |

Der teurere Stein erhöht die Materialkosten um 2,7686 €/m². Die kürzere angenommene Arbeitszeit spart 2,60 €/m². Es verbleiben **0,1686 €/m²** Unterschied. Bereits kleine Abweichungen beim Zeitbedarf können die Reihenfolge ändern. Für [T8 365](https://www.schlagmann.de/media/upload/service/datenblaetter/Planziegel-aussen/T8.pdf) berechnet die Library 155,0789 €/m². Der Muster-EP von 116,88 €/m² bleibt als eigenständige Referenz erhalten.

**Kalkulationsgrenzen.** Der Satz von 52 €/h, Gerätekosten und Zugaben sind Planungsannahmen. Das gilt auch für die eigenständig angesetzten Verbräuche und Sätze der übrigen Gewerke. Die [Aufstellung](URKALKULATION.md) kennzeichnet Herstellerlisten und Annahmen je Zeile. Für Pauschalpositionen wie die Dacheindeckung sind exemplarische Dachgrößen hinterlegt. Diese sind vor Verwendung auf das konkrete Objekt umzustellen. Putz, Anschlüsse, Gewebe, etwaige Nebenleistungen, Fracht, Steuerbasis, Rabatte und tatsächlich mitgeliefertes Zubehör prüfen. Im S9-Beispiel wurden Mörtel bzw. Kleber als enthalten behandelt. Für den [S-Pz 240](https://www.schlagmann.de/media/upload/service/datenblaetter/Schallschutz/S-Pz.pdf#page=2) fließen 120 Liter Füllbeton je m² als eigene Zeile ein. Bei [Erbersdobler](https://www.erbersdobler-ziegel.de/fileadmin/user_upload/downloads/datenblaetter/hlz_block_kleinformate_1.pdf) werden Mörtel und Stein getrennt gerechnet.

[LV](../vectoplan-lv/src/library/quantities.py) rechnet bei abweichenden Mengen je Zeile mit physischer Bezugsmenge × Verbrauch × (1 + Zugabe/100) ÷ LV-Menge. Eine fehlende oder auf null gerundete LV-Menge erzeugt keinen Vorschlag. Die Gruppenmenge hat drei Dezimalstellen. Faktor und Satz werden vor der Multiplikation auf vier Stellen gerundet. Das unveränderte Referenzbeispiel mit 27 m² ergibt 53,00 € EKT, 60,00 € Basis-EP, 72,60 € Angebotspreis und 1.960,20 € netto. Diese Testwerte sind unabhängig vom S9-Beispiel.

## Übergaben und Schutz vor Verwechslung

| Bereich | Geprüfter Stand | Verbleibende Grenze |
|---|---|---|
| 0–1 · CAD und Core | Der [Wandtest](scripts/check_wall_transfer.py) prüft 24 m² für eine 10 m lange, 2,40 m hohe Wand, Rollen und Wanddicken, Holz ohne Ziegelpreis, abgelaufene Leistungen und den Hinweis bei Konzeptkörpern. Eine CAD-Öffnung mit 37,5 mm Überstand bleibt in Statik gesperrt. | [Core](../vectoplan-core/src/construction/wall_spec.py) und der CAD-Adapter haben weiterhin unterschiedliche Laufzeitsprachen. Änderungen an den Wandregeln benötigen den gemeinsamen Vergleichstest. |
| 1–2 · Identität | Für Einzelzuordnungen erhält die Wand eine eigene Kennung. Eine im Test davor eingefügte Wand erbt die Zuordnung nicht. Typzuordnung und Einzelzuordnung bleiben getrennt. Geometrie, Bauweise, Tragfunktion, Ausführung und Revision müssen zur [gewählten Leistung](../vectoplan-lv/src/library/routing.py) passen. | Der bestehende CAD-Verweis im Mengenauszug bleibt zusätzlich erhalten. Es gibt keine vollständige Vorgängerhistorie für jede Teilung oder Neugenerierung im Editor. Alte Aufbauten ohne Produktstand neu prüfen, speichern und zuordnen. |
| 3 · Kosten | [Privates Preisbuch](routes/work_catalog.py), [LV-Vergleich](../vectoplan-lv/static/lv/js/library-estimates.js), [Sammelübernahme](../vectoplan-lv/src/library/supplement.py) und [preisfreier Bedarf](../vectoplan-lv/src/costing/materials.py). Die technische Produktrevision enthält keine Preise. | Ein verwaltetes Firmenangebot mit mehreren regionalen Lieferverträgen und Steuerregeln ist weiter separat zu pflegen. Die Vorlagen liefern einen kalkulierbaren Entwurf. |
| 4 · Fachmodule | Bei sieben Außenwänden bleiben 130,894 m² und der Wärmeleitwert gleich. Das geprüfte Beispiel wechselt in Statik von fₖ 6,8 auf 5,3 N/mm² und von 10,0 auf 8,5 kN/m³. Der [Statikadapter](../vectoplan-statik/src/projects/brick_selection.py) berücksichtigt das abweichende γM für Dryfix. [Energie](../vectoplan-energie/frontend/energy-assemblies.js) zeigt den Produktstand. [Schall](../vectoplan-schall/src/materials.py) lässt fehlende Direktwerte offen. Pz-I ist von tragender Wahl ausgeschlossen. | Die vorhandenen Fachverfahren bleiben maßgeblich. Das Produkt ersetzt keine Zulassungsprüfung. Ein angenommener Anschluss bleibt eine Vorberechnung. Vollständige Freigaben pro Dokument und Fach sowie eine zentrale Änderungsansicht aller Projektfolgen fehlen. |
| 5 · Lieferungen | Vorschau und Rücknahme im Artikelregister, Seitennavigation, Suche und isolierte Lastmessung. Wiederholung auf gleichen Daten erzeugt keinen weiteren Datensatz. | Neue Registereinträge enthalten noch keine automatisch freigegebenen Systemkennwerte. Die Anbindung eines neuen Rechenprodukts erfordert Prüfung der technischen Daten und seines Leistungsrezepts. |
| 6 · Tragwerke | Der [CAD-Export](../vectoplan-cad/static/cad/js/studio_structure.js) liefert das Stabmodell. [Statik](../vectoplan-statik/src/solvers/skeleton.py) misst Flächen und rechnet begrenzte lineare Lastfälle. LV unterscheidet Achslängen, Hüllmaße und Systeme. | Die Studie wird über eine Datei übertragen. Räumliche Stabilität, Verbindungsmittel, nichtlineare Gitterschalen, gekrümmte Schalen mit Biege- und Membranwirkung und hybride Gebäudenachweise sind offen. |

### Artikelimport und Wiederholbarkeit

In der Library unter „Erstellen“ eine bestehende Familie wählen. Im Bereich „Herstellerkatalog“ die Organisations-ID angeben und „Artikellieferung prüfen und importieren“ öffnen. Eine JSON-Lieferung einfügen, die Vorschau auf Konflikte prüfen und neue Einträge als Entwürfe speichern. „Beispiel einsetzen“ dient dem Test der Eingabe. Die isolierte Browserprüfung hat einen Testartikel angelegt und anschließend zurückgenommen.

Die [Importschnittstelle](routes/manufacturer_products.py) erwartet `POST /api/v1/vplib/manufacturer-products/import`. Pro Lieferung gelten eine bestehende Familie, ein aktiver Hersteller, eine Quelle, ein Datum und ein bis 500 Artikel. Der [Integrationstest](tests/test_product_import.py) zeigt den vollständigen Ablauf. Die Vorschau lässt sich mit einer Lieferung wie diesem fiktiven Beispiel prüfen.

```json
{
  "action": "preview",
  "family_ref": "vplib:test",
  "manufacturer_org_id": "m1",
  "source": "Testdatenblatt, Ausgabe A, Seite 1",
  "date": "2026-10-01",
  "items": [{
    "sku": "P0",
    "product_name": "Teststein",
    "properties": {"width_mm": 115},
    "locations": [{"name": "Werk", "radius_km": 50}]
  }]
}
```

Die Vorschau benennt neue, gleiche und konfliktbehaftete Artikel, geänderte Felder und die bisherige Quelle. Für die Übernahme dieselbe Lieferung mit dem zurückgegebenen `batch` und `action="apply"` verwenden. Bei Konflikten bleibt die gesamte Lieferung unangetastet. Die Artikel entstehen als Entwürfe. Der ursprüngliche Bearbeiter kann sie mit `action="withdraw"` und derselben Lieferung deaktivieren, solange der Stand unverändert und ungeprüft ist. Die Freigabe läuft über die bestehende Produktverwaltung. Diese Schnittstelle ist für den Artikelstamm vorgesehen. Einkaufspreise und Vertragskonditionen gehören ausschließlich in das geschützte Preisbuch.

Zur Erweiterung der Fachsysteme die [Produktdaten](src/library/definitions/data/acoustic_materials.v1.json), [Bemessungsangaben](src/library/definitions/data/assembly_design.v1.json) und [Einsatzmengen](src/library/definitions/data/masonry_costs.v1.json) unter derselben Systemkennung prüfen. Bei Herstellerwechsel keine Werte vom Vorgänger kopieren. Fehlende Kennwerte als offen behandeln. Bei Änderung der Daten den Library-Export und den vorhandenen Servergenerator ausführen. Die Übernahme in laufende Projekte erfolgt nach Vergleich.

### Tragwerke aus den Bildbeispielen

Die eigenständige Statik-Startseite verlinkt auf `/statik/stabstudie`. Eine Datei aus „Stabmodell“ laden, die Ansicht drehen und die offenen Teile prüfen. Für den Rechenfall die Angaben zu Querschnitt, Material, lokaler Orientierung, Lagerung, Knotenlasten und Beleg im JSON-Editor ergänzen. Die Eingaben und Resultate lassen sich zusammen sichern. [Ausführbare Beispiele](../vectoplan-statik/tests/test_skeleton.py) enthalten ausschließlich Testwerte.

- **Holzgitternetz.** 45 Knoten und 76 Stäbe aus dem parametrischen CAD-Testfeld. Mit synthetischen Materialwerten, vier festen Lagern und 45 Knotenlasten von je 100 N ergab die vertikale Summe der Reaktionen 4.500 N. Das Gewicht wird bei belegter Dichte aus Querschnittsfläche × Achslänge × Dichte × 9,81 ausgewiesen. Für den Lastfall muss es ausdrücklich angesetzt werden. Gleiche Endkoordinaten erzeugen im Export einen gemeinsamen Knoten. Die Verbindung ist im Einzelfall zu prüfen.
- **Gewellte Hoffläche.** Das Beispielnetz hat einen äußeren Rand und sieben Öffnungen. 416 Flächen ergeben 1.436,452 m², die Verfeinerung auf 1.664 Flächen ergibt 1.429,973 m². Die zugehörige feinere Projektion beträgt 1.420,062 m². Diese Differenzen beschreiben die Diskretisierung des Testmodells. Das Ergebnis enthält weder eine Schalenbemessung noch ein automatisch bestellbares Betonvolumen.
- **Stahlrahmen.** Das Portal mit zwei 3,8 m hohen Stützen und 7 m Träger liefert 14,6 m Achslänge. Zwei symmetrische Knotenlasten von 100 N ergeben je 100 N vertikale Auflagerreaktion. Das Hüllrechteck liefert kein Stahlgewicht. Ein Hallenmodell mit wechselnden Torstellungen, Akustik und ausgesteiften Kernen erfordert weitere Lastfälle und Anschlussmodelle.

Der Solver verwendet lineare räumliche Balken oder reine Axialstäbe mit kleinen Verschiebungen und höchstens 120 Knoten sowie 600 Stäben pro Einzellastfall. Bei fehlenden Angaben, Mechanismen oder offenen Modellteilen entsteht kein freigegebener Nachweis. Vergleichsgrundlagen sind die [Balkenformulierung der TU Delft](https://teachbooks.tudelft.nl/computational-modelling/structural_linear/euler_bernouilli.html) und die [3D-Elementparameter von OpenSees](https://opensees.github.io/OpenSeesDocumentation/user/manual/model/elements/elasticBeamColumn.html). Der Handvergleich deckt Zug, Biegung um beide Achsen, Torsion und Auflagerreaktionen ab. Ein unabhängiger Vergleich kompletter realer Tragwerke durch eine Fachplanung steht aus.

## Prüfstand und Betrieb

Die Tests liefen gegen lokale Arbeitskopien, kurzlebige Testdatenbanken und lokale HTTP-Dienste. Keine Produktivdatenbank wurde befüllt. Der Gesamtstand wurde weder ausgerollt noch fachlich für ein Bauvorhaben freigegeben.

| Dienst | Auswahl | Ergebnis |
|---|---|---|
| Library | gesamte Python-Suite einschließlich parallel hinzugekommener Gebäuderezepte | 217 bestanden, 1 übersprungen |
| LV | gesamte Python-Suite | 166 bestanden |
| Core | Mengen und CAD-Studio | 15 bestanden |
| Server und App | Planung, Projektdateikatalog und LV-Einbettung | 2 + 21 bestanden |
| Statik | Planung, Wände, Schalen, Referenzen, Dach, CAD-Lasten, Gebäude, Stabstudie | 70 bestanden |
| Energie und Schall | vier Energie-Testmodule und Python-Suite Schall | 48 + 70 bestanden |
| Automatic Plan | Kontakte und Körper sowie Node-Tests des Feature-Modells | 8 Python- und 8 Node-Tests bestanden |
| CAD | Planungshost, Wandmaterial, Masse und Entwurf | 32 Node-Tests bestanden |

Über die in der Tabelle genannten Läufe hinweg wurden **617 Python-Tests und 40 Node-Tests** bestanden. Die zusätzlichen HTTP- und Browserläufe sind darin nicht enthalten.

Der Test für die rollenbasierte Herstellerverwaltung des privaten Builds setzt das hier fehlende Paket `platform_private` voraus. Die öffentliche Testumgebung prüft die Freigabe mit einem Testanbieter. Im privaten Build ist die echte Rollenprüfung noch auszuführen. App und Statik zeigten unter anderem Warnungen zu SQLAlchemy, Zeitstempeln und der PDF-Bibliothek.

Die [synthetische Lastprobe](scripts/benchmark_estimates.py) misst nach einem Aufwärmlauf 20 Durchläufe. p95 ist der 19. sortierte Wert. Die Speicherspalte zeigt die von Python erfasste Spitze eines weiteren Aufrufs. Die Artikelsuche lief mit SQLite im Speicher über den Flask-Testclient. Die Wandmessung umfasst Gruppierung, Ansatzrechnung und JSON-Ausgabe mit vorab geladenem Einzelrezept. Die Werte enthalten weder Netzwerkverzögerungen noch parallele Produktionslast.

| Datensätze | p95 | Ausgabe | Python-Spitze |
|---|---:|---:|---:|
| 1.000 Artikel | 5,80 ms | 11.841 B | 266 KiB |
| 10.000 Artikel | 10,94 ms | 11.841 B | 266 KiB |
| 100.000 Artikel | 58,27 ms | 11.841 B | 266 KiB |
| 100 Wände | 2,09 ms | 10.060 B | 47 KiB |
| 1.000 Wände | 20,89 ms | 51.467 B | 428 KiB |
| 10.000 Wände | 276,29 ms | 474.474 B | 4.247 KiB |

Das Produktregister liefert 100 Treffer pro Seite. Das LV lädt den Kostenkatalog pro Vergleich gesammelt. Der reguläre Mengenweg lässt die reinen Hochbauvorlagen weg. Bei Wachstum der Zahl privater Rezepte sind gezielte Abrufe der im Projekt referenzierten Rezeptrevisionen und eine Messung mit der Betriebsdatenbank sinnvoll.

### Prüfungen wiederholen

Im Serververzeichnis mit den jeweiligen Testabhängigkeiten und Node.js ausführen. Für abweichende Python-Umgebungen unterstützt der Wandtest `PY_AUTOMATIC_PLAN` und `PY_STATIK`. Der optionale Browsertest erwartet Playwright mit Chromium und unterstützt `VP_WEB_PYTHON`.

```powershell
python scripts/sync_planning.py --check
python scripts/sync_project_files.py --check
python services/vectoplan-automatic-plan/tools/sync_clients.py --check
python services/vectoplan-library/scripts/export_estimates.py --check
python services/vectoplan-library/scripts/check_wall_transfer.py
python services/vectoplan-library/scripts/check_estimates.py
python services/vectoplan-library/scripts/check_estimate_ui.py
python scripts/test_model_quantities.py
python services/vectoplan-library/scripts/benchmark_estimates.py
```

Der [Browserlauf](scripts/check_estimate_ui.py) ergänzt 113 Positionen, bestätigt den unveränderten T8-Projektpreis, prüft Dryfix, ändert einen Satz und stellt den Ausgangsstand als neue Revision wieder her. Der [HTTP-Test](scripts/check_estimates.py) schützt zusätzlich eine absichtlich bearbeitete Position und prüft die preisfreie Ausgabe. Der [Serververgleich](../../scripts/test_model_quantities.py) enthält den Weg über Chunk, Core und LV einschließlich GAEB X83/X84 und sechs PDFs.

**Übernahme in den Betrieb.** Die Arbeitskopien von Library, LV, Core, CAD, Statik, Energie, Schall und der Generator im Server gehören zusammen. Versionsstände vor Auslieferung abstimmen. Im privaten Testsystem mit getrennten Kostenbereichen starten. Ein laufendes LV zunächst als Entwurf vergleichen. Nach Prüfung von Einkauf, Lohn, Geräteansätzen, Lieferumfang und Abrechnung die Sätze als Firmenrevision speichern. Für die fachliche Nutzung gesondert Gültigkeit und Anwendungsbereich der Produktunterlagen bestätigen.
