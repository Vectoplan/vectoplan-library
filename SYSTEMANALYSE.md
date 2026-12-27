# Systemanalyse · VECTOPLAN Server und Library

> **Ausgangsstand vor der Umsetzung.** Die ursprünglichen Befunde bleiben hier zum Vergleich erhalten. [Aktueller Stand mit Tests und Grenzen](UMSETZUNG.md) · [Berechnete Urkalkulationen](URKALKULATION.md)

Arbeitsstand 22. Dezember 2026 · [Entwicklungsfahrplan](ENTWICKLUNGSFAHRPLAN.md) · [Prüfprotokoll mit Vergleichsläufen](PRUEFPROTOKOLL.md)

## 1 · Wie ein Bauteil durch das System läuft

**Der entscheidende Bruch liegt zwischen Fachplanung und Mengenermittlung.** Die Fachplanung kann einen versionierten S9-Aufbau erkennen. Die Mengenermittlung rekonstruiert dieselbe automatische Wand separat und verliert dabei die Identität des Systems. Das LV kann anschließend einen plausibel aussehenden Musterpreis für ein anderes Produkt anzeigen. Der geplante Katalogausbau würde die Zahl dieser mehrdeutigen Fälle erhöhen.

Geprüft wurden Startreihenfolge, Compose, Architekturunterlagen und die Aufgaben aller 18 Dienstverzeichnisse. Vertieft wurden die ausführbaren Wege von Library, Automatic Plan, CAD, Editor, Chunk, Core, App, Statik, Energie, Schall, LV, QS und Filecloud. Bei den übrigen Diensten liegt der Schwerpunkt auf den Schnittstellen. Betriebsdaten, private Firmenkataloge und laufende Nutzerprojekte waren nicht Teil der Prüfung.

### Tatsächliche Datenwege

```mermaid
flowchart TB
  App["App · Projekt, Rechte, Fachhefte"]
  Gen["Automatic Plan · Grundriss und Baukörper"] --> CAD["CAD · Entwurf und Bauteile"]
  App --> CAD
  App --> Ed["Editor · 3D-Welt"]
  Lib["Library · Aufbau, Produkt, Preisbuch"] -->|Aufbau über App| CAD
  Lib -->|Inventar| Ed
  Ed --> Ch["Chunk · Platzierungen"]
  CAD -->|gespeicherte Revision| Core["Core · Modell und Mengen"]
  Ch -->|Semantik| Core
  CAD -->|Fachgeometrie über App| SE["Statik und Energie"]
  Core -->|gespeichertes CAD über App| Sch["Schall"]
  Lib -->|Kataloge und generierte Daten| SE
  Lib -->|Akustikkatalog über App| Sch
  Core -->|Mengen, Lücke bei automatischen Wänden| LV["LV · Position und Urkalkulation"]
  Lib -->|Leistungen und Produktidentitäten| LV
  LV -->|preisfreier Bedarf| QS["QS · Freigabe"]
  QS --> FC["Filecloud · Projektakte"]
  LV --> FC
```

Die Pfeile zeigen Datenflüsse. Teilweise holt der Empfänger die Daten ab. Fachberichte und weitere Dateiübergaben sind im [Ablagekonzept](../../docs/PROJEKTDATEIEN.md) beschrieben.

### Dienste und Zuständigkeiten

Der [Starter](../../../../start.py) koordiniert Auth, Plattform, BigData-Geo und Server. Die [Server-Compose-Datei](../../docker-compose.yml) ergänzt die 18 Anwendungsbereiche um Datenbanken, Initialisierung, Übersetzungsengine, Karten-Cache und Abgleichaufgaben. Ein Ordner entspricht daher nicht zwingend einem laufenden Container. Bei OpenLayer lautet der Compose-Name `openlayer`.

| Dienst unter `services/` | Rolle im untersuchten System | Konsequenz für die Library |
|---|---|---|
| [App](../vectoplan-app/services/planning.py) | Projektzugang, Arbeitsbereiche, Rechte, Weiterleitung und Fachstände | Projektkontext serverseitig bestätigen. Preisbuchbereich und Projektbereich unterscheiden. |
| [Automatic Plan](../vectoplan-automatic-plan/README.md) | Berechnet Varianten eines Regelgeschosses, liefert gemeinsame Geometriefunktionen | Wandrollen und Geometrie in der gemeinsamen Quelle pflegen. |
| [CAD](../vectoplan-cad/static/cad/js/studio_draft.js) | Entwurfsmodell, lokale Körper, automatische Geschosse, Öffnungen und Referenzen zur Welt | Konkrete Produktwahl mit dem Bauteil und seinem Verlauf sichern. |
| [Editor](../vectoplan-editor/src/clients/library_client.py) | 3D-Welt, Inventar und Platzierung über Dienstadapter | Familie und Variante beim Platzieren erhalten. Sichtbarkeit und Detailstufe dürfen Mengen nicht verändern. |
| [Chunk](../vectoplan-chunk/routes/chunks.py) | Weltzustand, Objektinstanzen und kompakte Platzierungssemantik | Mehrere Zellen desselben Objekts dürfen nur einmal zählen. |
| [Core](../vectoplan-core/routes/construction.py) | Projektzuordnung, CAD-Revisionen, Weltbezug, Importe und Mengenauszug | Führende Quelle der gespeicherten Instanzen und ihrer auswertbaren Geometrie. |
| [Library](README.md) | VPLIB-Pakete, Definitionen, Hersteller, Produkte, Aufbauten, Leistungen und Preisbücher | Wiederverwendbare fachliche Daten und ihre Herkunft. |
| [Statik](../vectoplan-statik/src/projects/rule_profile.py) | Projektprofil, Lasten, Solver, Vorbemessung und Rechenheft | Entscheidet über zulässige Ansätze und Grenzen des Rechenmodells. |
| [Energie](../vectoplan-energie/docs/Waermeschutz.md) | Schichtauswertung, Hülle, Bilanz, Varianten und Bericht | Verwendet die tatsächlich zugeordneten Schichten und dokumentierte Abweichungen. |
| [Schall](../vectoplan-schall/src/extract.cjs) | Geometrie aus gespeichertem CAD, Raumbeziehungen, Übertragungswege, Prüfregister | Braucht vollständige Systembedingungen, Flanken und Anschlüsse. |
| [LV](../vectoplan-lv/src/library/link.py) | Ausschreibung, Modellabgleich, Kalkulation, Angebot, GAEB und Abrechnung | Führt Projektpreise, lokale Abweichungen und verbindliche Positionen. |
| [QS](../vectoplan-qs/app.py) | Materialbedarf, Dokumentbezug, projektbezogene Prüfung und Freigabe | Braucht Produktstand und Bedarf ohne Einkaufspreise. |
| [Filecloud](../vectoplan-filecloud/README.md) | Projektakte, Dateiversionen, Verknüpfungen und QS-Verlauf | Bestätigte Stände über den vorhandenen Projektdatei-Client ablegen. |
| [Converter](../vectoplan-converter/routes/bridge.py) | Import, Normalisierung und Konvertierung | Fremdkennungen behalten. Unsichere Produktzuordnungen zur Prüfung geben. |
| [OpenLayer](../vectoplan-openLayer/routes/map.py) | Projektkarte, Grundstück und Standort | Kann Region für Verfügbarkeit und Transport liefern. Preise benötigen einen eigenen Beleg. |
| [Visualization](../vectoplan-visualization/README.md) | Bildberechnung und Renderaufträge | Materialdarstellung darf von technischen Eigenschaften getrennt variieren. |
| [Mail](../vectoplan-mail/routes/mail.py) | Projektpost und Schriftverkehr | Lieferantenangebote sind mögliche Preisbelege. Ihre Übernahme bleibt ein eigener Vorgang. |
| [Language](../vectoplan-language/routes/translate.py) | Übersetzungsdienst | Übersetzbare Bezeichnungen von stabilen Produkt- und Eigenschaftskennungen trennen. |

## 2 · Was die Library heute tatsächlich enthält

| Ausgelieferte Daten | Beobachteter Stand | Bedeutung |
|---|---|---|
| [Standardpakete](standard_library/v1/catalog.json) | 55 Familien, 362 eindeutige Paare aus VPLIB-UID und Variante. 23 Familien Hochbau, je 16 Tief- und Ingenieurbau. | Solider geometrischer und semantischer Grundbestand. Alle 55 Herstellerverträge stehen auf `generic`. |
| [Mauerwerkswand](standard_library/v1/packages/hochbau/waende/mauerwerkswaende/mauerwerkswand/variants/index.json) | 115, 175, 240, 300, 365, 425 mm. Die 115-mm-Variante heißt intern `default`. | Beispiel für eine Falle bei der Migration. Aus der Dicke allein lässt sich keine interne Kennung ableiten. |
| [Definitionen](src/library/definitions/data) | 86 Variablen, 24 Einheiten, 19 Materialien, 19 Familienprofile, 8 Variantenprofile, 33 Profilbindungen, 14 Dokumenttypen und 47 Schraffuren. | Felder wie `structural.compressive_strength`, `thermal.lambda_value` und `acoustic.sound_reduction_db` sind vorhanden. Ein Feldname belegt weder die Wertart noch seine Anwendbarkeit. |
| [Thermik](src/library/definitions/data/thermal_materials.v1.json) | 10 Einträge, alle `planning`. | Generische Planungsannahmen bleiben als solche kenntlich. |
| [Akustik](src/library/definitions/data/acoustic_materials.v1.json) | 7 Familien, 6 Schlagmann-Wandsysteme, 1 Trittschalldämmung, 5 weitere Komponenten. | S-Pz 175/240/300, T1,2 115, S9 365 und Pz-I 115 M5. |
| [Bemessungsdaten](src/library/definitions/data/assembly_design.v1.json) | 5 Mauerwerksdatensätze, 1 S9-Anschlussfamilie mit 4 Details und ein Bodenrezept. | Pz-I 115 M5 ist nichttragend. Im [Statikregister für tragende Kästen](../vectoplan-statik/src/projects/box_products.py) gibt es derzeit keinen freigegebenen Eintrag. |
| [Paketpreise](src/vplib/pricing_contract.py) und [Leistungen](routes/work_catalog.py) | 0 von 362 Paketpreisregeln vollständig. Das initiale Preisbuch enthält 24 Leistungen, darunter 6 Mauerwerksvorlagen mit Lohn und Material nach Volumen. | Die ausgelieferten Vorlagen sind unbepreist. In einer Firma erfasste Sätze liegen getrennt. Ihre Anzahl und Qualität sind unbekannt. |

**Vier heute getrennte Identitäten**

1. [Familie und Variante](src/library/services/standard_library_source_service.py) bestimmen die technische Grundform. Die Datenbank dient als Laufzeitindex, für Standardfamilien überlagern die Paketquellen den Index. Der Preisbuchweg liest seinerseits die mitgelieferten Varianten vom Dateisystem.
2. [Herstellerregister](models/manufacturer_registry.py) und [Produktvariante](models/creative_library.py) kennen Organisation, Standorte, Rechte, Familie, optionale Basisvariante, SKU, GTIN, Verfügbarkeit, Status und freie JSON-Eigenschaften. Die Kombination aus Familie, Organisation und SKU ist eindeutig. Der [Produktendpunkt](routes/manufacturer_products.py) ändert Eigenschaften am aktuellen Datensatz. Eine unveränderliche, für alle Verbraucher auflösbare technische Produktrevision fehlt in diesem Weg.
3. [Projektaufbauten](routes/library_definition_routes.py) sind nach Projekt, ID und Version gespeichert. [Die App](../vectoplan-app/services/assemblies.py) leitet den Bereich aus dem Projekt ab. [Die Auflösung](src/library/services/assemblies.py) prüft Rolle, Familie, Dicke, Tragfunktion und Quellen. Ein benanntes Wandsystem darf aktuell genau eine Kernschicht ohne zusätzliche Materialreferenz haben. Zusätzliche Bodenlagen haben eigene Regeln. Ein vollständiger Wandaufbau mit Putz und Dämmung braucht eine Erweiterung.
4. [Leistungen und Preisbücher](routes/work_catalog.py) sind je Kostenbereich versioniert. Die [App](../vectoplan-app/services/workspace_embed_service.py) nutzt Konto, ersatzweise Eigentümer oder Projekt, und bindet Projekt, Rolle und Ablauf an den Zugriff. Der [Produktabruf](../vectoplan-lv/routes/materials.py) liefert freigegebene Identitäten. [LV-Kostenzeilen](../vectoplan-lv/src/costing/service.py) speichern Namen und IDs, SKU, Gewerk und Wiki-Verweis. Eine technische Revision oder Systemkennung gehört derzeit nicht zu diesen Feldern.

**Die erste Aufgabe ist die Verbindung von Herstellerartikel, Statikdatensatz und Leistungsrezept.** Ein System wie `schlagmann_s9_365` ist fachlich erkennbar, besitzt in diesem Auszug aber keine verbindliche Verknüpfung zu einer konkreten `product_uid`. Die bestehende Struktur erlaubt mehrere Artikel pro Familie und sollte erhalten bleiben.

## 3 · Wie die Fachmodule entscheiden

| Weg | Was bereits funktioniert | Wo die Aussage endet |
|---|---|---|
| **CAD → Aufbau** | [CAD](../vectoplan-cad/static/cad/js/planning_host.js) speichert die gewählte Version im regulären Verlauf unter `automatic.assemblyBindings`. [Der Adapter](frontend/assembly-bindings.js) verwendet Rolle, Familie, Breite, Tragfunktion und Ausbauhöhe. Lokale Schichten oder ein lokales System haben Vorrang. | Die Zuweisung gilt typweise in ausgewählten automatischen Gebäuden. Zwei gleichartige Wände brauchen für abweichende Artikel eine ausdrückliche Einzelzuordnung. Freie Körper und Importe haben diesen Weg nicht durchgängig. |
| **CAD → App → Statik** | Die [App](../vectoplan-app/services/structural_book.py) prüft den Modellstand. [Statik](../vectoplan-statik/src/projects/brick_selection.py) validiert ID, Revision, Art, Dicke, Familie, Rolle und Wichte gegen den erzeugten Katalog. Im CAD-Modus mit automatischer Ziegelauswahl stammen fₖ und Festigkeitsklasse aus dem System. | Der Client liefert die Fachgeometrie. Ein bestätigter Revisionsschlüssel allein verifiziert nicht jede Geometrieangabe. Der [Projektweg](../vectoplan-statik/src/projects/rule_profile.py) ist auf Vorbemessung begrenzt, `approved=False`. [Referenzprodukte](../vectoplan-statik/src/projects/brick_selection.py) bei fehlender Bindung bleiben Annahmen. |
| **CAD → Energie** | [Energie](../vectoplan-energie/frontend/energy-assemblies.js) priorisiert passende gespeicherte Fachpositionen, dann eingefrorene Aufbauschichten, lokale CAD-Schichten und Katalogansätze. Der Dienst [prüft Schichten und flächengewichtete Werte](../vectoplan-energie/tests/test_assemblies.py). | Gespeicherte Einzelwerte können eine neue Wahl übersteuern. Sichtbar machen, welche Quelle gilt. Eine einzelne Kernschicht bildet den fertig verputzten Wandaufbau nicht vollständig ab. |
| **Core → App → Schall** | [Die App](../vectoplan-app/services/acoustic_book.py) liest das gespeicherte Modell, den Akustikkatalog und den passenden Statikstand. [Schall](../vectoplan-schall/src/materials.py) vergleicht Systemdaten und kennzeichnet widersprüchliche Zuordnungen. | Ein geprüfter Direktwert lässt Flanken und Anschlüsse offen. In der [vorhandenen Projektprüfung](../../docs/WANDOEFFNUNGEN-ANSCHLUESSE.md) waren 0 von 238 bzw. 0 von 464 Wandabschnitten vollständig prognostiziert. Das sind dokumentierte Vergleichsstände, keine neuen Projektmessungen. |
| **Core → LV** | [Core](../vectoplan-core/routes/construction.py) verbindet das gespeicherte `cad-design-v1`, die Chunk-Welt und bereite CAD-Bridge-Importe. Fingerabdruck, Revision, Anzahl und Versionswechsel werden geprüft. Die [Mengenermittlung](../vectoplan-core/src/construction/quantities.py) vereinigt überlappende rechteckige Abzüge. | Bei automatischen Wänden fehlen u. a. Material, System und Aufbau im Mengenbeitrag. Bei freien Körpern gelten andere Grenzen. Technisch vollständige Übertragung bedeutet noch keine vollständige fachliche Erfassung. |
| **LV → QS → Filecloud** | [LV](../vectoplan-lv/src/costing/materials.py) bildet Bedarfe aus gespeicherter Menge und Materialansatz. Bekannte Teilmengen sind von fehlenden Werten getrennt. QS speichert Freigaben und Belege nach Projektstand. | Produktrevision und Ausführungsverfahren fehlen im Gruppenschlüssel. Gebinde, Mindestmengen und Umrechnung benötigen definierte Regeln. |

### Drei Stellen mit unmittelbarer Auswirkung auf Kosten

**1. Automatik liest andere Merkmale als die Fachplanung.** [`wallSpecs`](../vectoplan-automatic-plan/shared/automatic_plan.js) wählt die Dicke auch nach Wandrolle, [`planning_geometry.js`](../vectoplan-cad/static/cad/js/planning_geometry.js) berücksichtigt Höhe, Versatz und örtliche Zuordnung. [`automatic()`](../vectoplan-core/src/construction/quantities.py) verwendet für normale Wände Geschosshöhe sowie `manualWidth` oder Außen-/Innenstandard. Die Zeile erhält `assumed=True`. Im Vergleichslauf bleibt der Zeilen-Hash beim Wechsel S9 → Holz gleich. Die Revision des gesamten Modells kann sich trotzdem ändern.

**2. Die Oberfläche nutzt einen anderen Weg als der grüne Integrationstest.** [Neue LV-Verknüpfungen](../vectoplan-lv/static/lv/js/model.js) starten mit `routing=True` und `initial=False`. [Die Zielwahl](../vectoplan-lv/src/library/routing.py) kann auch ohne eindeutiges Rezept einen Titel und ein [historisches Muster](../vectoplan-lv/src/lvs/template_defaults.py) wählen. Bei fehlendem Material akzeptiert der Mustervergleich eine Wand nach Dicke. Die Holzregel in [`lv_targets.json`](routes/lv_targets.json) erwartet zudem `wood`, der CAD-Adapter liefert `timber`. Nur das Durchreichen des Rohwertes würde diesen Unterschied nicht lösen.

Das [Hochbaumuster](../vectoplan-lv/src/lvs/templates/hochbau-neubau.json) enthält 13 Titel und 113 Positionen, Preisstand 27.05.2021. `06.010` ist ein T8 mit 365 mm und 116,88 €/m². `06.030` ist ein T-0,8 mit 240 mm und 42,49 €/m². [`link.sync`](../vectoplan-lv/src/library/link.py) kann eine passende unbenutzte Musterposition belegen oder für eine neue Position `defaultEP` einsetzen. Vorhandene EP bleiben grundsätzlich bestehen. Die Stichprobe belegt einen falschen **Preisvorschlag**, keine ausgeführte Fehlbuchung.

**3. Gültigkeit kann beim Umformen verloren gehen.** Die direkte [Rezeptprüfung](../vectoplan-lv/src/library/quantities.py) prüft das Datum der Leistung und der einzelnen Sätze. Beim Erzeugen des Zielobjekts kopiert [`route`](../vectoplan-lv/src/library/routing.py) die Zeilen, aber unter anderem nicht `date`, `until` und `source` der Leistung. Der Test mit abgelaufener Leistung ergibt dadurch einen Vorschlag von 80 €/m². Auch die Leistungsidentität muss im Nachweis erhalten bleiben.

## 4 · Betriebs- und Skalierungsrisiken

| Befund | Konkrete Auswirkung | Empfohlene Maßnahme |
|---|---|---|
| [`sync_clients.py`](../vectoplan-automatic-plan/tools/sync_clients.py) weicht von CAD ab. [Schall](../vectoplan-schall/Dockerfile) übernimmt CAD-Dateien und ruft `openingAudit` direkt auf. | Ein erneutes Verteilen der älteren Quelle könnte die Prüfung entfernen. | Zuerst beide Stände zusammenführen, Regression für Öffnungen an Wandenden, danach Spiegel neu erzeugen. |
| [`sync_planning.py`](../../scripts/sync_planning.py) erzeugt Statikprodukte aus Schall- und Bemessungs-JSON sowie Anschluss- und Bodendaten. Statik prüft gegen eine aktive Designrevision. | Eine globale Revision kann unveränderte Altprodukte betreffen. Ein Artikel ohne Akustikeintrag lässt sich über diesen Generator derzeit nicht als Mauerwerksprodukt auflösen. | Versionierte Fachauszüge pro System, gemeinsames Freigabeverzeichnis, alte Stände reproduzierbar halten. Keine Abfrage je Berechnungselement. |
| [`material-products`](routes/work_catalog.py) liefert höchstens 100 Treffer und `more`. Aufbauten werden mit den kompletten Fachkatalogen übertragen. | Bei großem Bestand sind weitere Treffer ohne engere Suche nicht erreichbar. Kataloggröße wirkt sich auf jeden Projektaufruf aus. | Stabile Seitennavigation, Filter nach System und Werk, getrennte Katalog- und Projektantworten, Bündelabruf für IDs und Versionen. |
| [Preisbücher](routes/work_catalog.py) schreiben vollständige Listen je Revision. [LV-Verlauf](../vectoplan-lv/models/model_link.py) enthält je Lauf Modell, Buch und Gruppen. [Client](../vectoplan-lv/src/library/model_client.py) begrenzt eine Antwort auf 32 MiB. | Wiederholte Speicherung und Übertragung wachsen mit dem Gesamtbestand. Die untersuchte Startauswahl aus Leistungen, Varianten, Einheiten und Zielen belegt bereits rund 102 kB als kompaktes JSON ohne HTTP-Kompression. | Unveränderliche Revisionen einmal speichern, nur verwendete Einträge und ihre Nachweisreferenzen je Lauf festhalten. Exporte müssen offline nachvollziehbar bleiben. |
| Sichtbares LV prüft alle 20 s, [Worker](../vectoplan-lv/src/library/worker.py) standardmäßig alle 60 s unter PostgreSQL-Sperre. [Schall](../vectoplan-app/services/acoustic_refresh.py) hat einen eigenen Abgleich. | ETags sparen Übertragung. Bei Änderungen erfolgt eine breite Neuberechnung. Die Prüfungen sind keine Messung eines Engpasses. | Erst Laufzeiten und Datenvolumen messen. Danach Änderungen je Projekt bündeln, selektiv neu berechnen und periodisch gegen den vollständigen Lauf prüfen. |
| [Rechteschnittstelle](src/authorization/policy.py) hat einen freizügigen Open-Source-Standard. [Anlage und Änderung](routes/manufacturer_products.py) behandeln den Status unterschiedlich. | Ein genehmigter Status ist für sich noch kein Nachweis einer fachlichen Freigabe. | Freigabeübergang einheitlich prüfen, Bearbeitung freigegebener technischer Inhalte als neue Version führen. Firmenrollen und Fachprüfer im vorgesehenen Betriebsmodus testen. |

Die vorhandene [Projektablage](../../docs/PROJEKTDATEIEN.md) und die [QS-Anbindung](../../docs/MATERIALBEDARF_UND_QS.md) bieten bereits Versionierung und Freigabewege. Vorschauen bleiben außerhalb der Projektakte. LV-Änderungen nutzen die vorhandene Warteschlange beim Transaktionsabschluss. Ein zusätzlicher Dienst ist für die ersten Schritte nicht erforderlich.
