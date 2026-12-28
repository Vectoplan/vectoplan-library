# Urkalkulation · Hochbau und Mauerwerk

**Preisstand 2026-12-22 · Schätzung vor Gemeinkosten und Zuschlägen.** Die Firmenmusterpreise gehen an keiner Stelle in die Berechnung ein. Alle Beträge in Euro je Leistungseinheit. Die Spalte EKT enthält die Summe der Einzelkosten.

128 Leistungen · 113 Hochbaupositionen · 394 Kostenzeilen. Positionen mit Produktbezug sind einmal gezählt. Zusätzliche Systeme stehen am Ende. Die laufende Nummer im Projekt kann abweichen.

Bezugsmenge und Abrechnungsmenge sind hier je eine Einheit. Im LV können beide abweichen. Der Verbrauch inklusive Zugabe und der Satz werden vor der Multiplikation auf vier Stellen gerundet. Die Zeilenergebnisse fließen vor der Anzeigerundung in die Summe ein.

Sätze ohne Preislink sind eigene Planungsannahmen. Bei verlinkten Listenpreisen sind Steuerbasis, Einkaufskonditionen, Lieferumfang, Fracht, Gebinde und Gültigkeit vor Verwendung zu klären. Angebote und manuelle Projekteingaben werden hier nicht abgebildet.

[Bedienung und Grenzen](UMSETZUNG.md) · [Berechnung](src/library/services/estimates.py) · [Ansätze Hochbau](src/library/definitions/data/hochbau_costs.v1.json) · [Ansätze Mauerwerk](src/library/definitions/data/masonry_costs.v1.json)

| Muster | Leistung | Einheit | EKT |
|---|---|---|---:|
| 01.010 | [Gesamtbauleitung](#hochbau-01-010) | psch | 2880,0000 |
| 01.020 | [Eingabeplanung](#hochbau-01-020) | psch | 1728,0000 |
| 01.030 | [Ausführungsplanung](#hochbau-01-030) | psch | 3456,0000 |
| 01.040 | [Statik- und Brandschutznachweis](#hochbau-01-040) | psch | 3654,0000 |
| 02.010 | [Baustelleneinrichtung](#hochbau-02-010) | psch | 8034,0000 |
| 02.020 | [Verlängerung Vorhaltezeit Baustelleneinrichtung](#hochbau-02-020) | Wo | 723,0000 |
| 02.030 | [Bauleistungsversicherung](#hochbau-02-030) | psch | 480,0000 |
| 03.010 | [Oberbodenabtrag](#hochbau-03-010) | m² | 2,7160 |
| 03.020 | [Geländeplanie nach Abtrag des Oberbodens](#hochbau-03-020) | m² | 2,1680 |
| 03.030 | [Baugrubenaushub](#hochbau-03-030) | m³ | 5,6080 |
| 03.040 | [Oberbodeneinbau](#hochbau-03-040) | m² | 2,4240 |
| 03.050 | [Abtransport](#hochbau-03-050) | m³ | 21,1700 |
| 03.060 | [Fundamentaushub](#hochbau-03-060) | m³ | 15,0800 |
| 03.070 | [Rohrgrabenaushub](#hochbau-03-070) | m³ | 32,3000 |
| 03.080 | [Kranstellplatz auskoffern und mit Frostschutz verfüllen](#hochbau-03-080) | m² | 20,5800 |
| 03.090 | [Kapillarbrechende Schicht Dränage](#hochbau-03-090) | m³ | 63,0800 |
| 03.100 | [Filtervlies & Dränagerohr](#hochbau-03-100) | m | 10,6880 |
| 04.010 | [Kabelschutzrohr bzw. Rohrdurchführung Versorgung](#hochbau-04-010) | St | 172,2000 |
| 04.020 | [KG DN 100-150](#hochbau-04-020) | m | 20,6250 |
| 04.030 | [wasserdichte Rohrdurchführungen](#hochbau-04-030) | psch | 348,0000 |
| 04.040 | [Kontrollschacht](#hochbau-04-040) | St | 1725,8000 |
| 05.010 | [Kapillarbrechende Schicht](#hochbau-05-010) | m³ | 63,0800 |
| 05.020 | [Trennlage aus PE-Folie, 200 µm](#hochbau-05-020) | m² | 1,5184 |
| 05.030 | [Fundamentbeton C16/20](#hochbau-05-030) | m³ | 183,1300 |
| 05.040 | [Fundamenterder, Ringerder & Funktionserder](#hochbau-05-040) | m | 17,9500 |
| 05.050 | [Perimeterdämmung unter Bodenplatten WLG035 d 120 mm](#hochbau-05-050) | m² | 24,3880 |
| 05.060 | [Perimeterdämmstreifen 120 mm stirnseitig Bodenplatte](#hochbau-05-060) | m² | 30,8160 |
| 05.070 | [Bodenplatte C25/30, d 25 cm](#hochbau-05-070) | m² | 88,4602 |
| 05.080 | [Bodenplatte C25/30, d 15 cm](#hochbau-05-080) | m² | 58,6880 |
| 05.090 | [Stahlbetonstützwände, 25 cm, C20/25](#hochbau-05-090) | m² | 147,9129 |
| 05.100 | [Perimeterdämmung 120 mm an Kellerwänden](#hochbau-05-100) | m² | 34,5400 |
| 05.110 | [Deckenplatte als Elementdecke KG, d 20 cm](#hochbau-05-110) | m² | 100,4596 |
| 05.120 | [Deckenplatte als Elementdecke EG, d 20 cm](#hochbau-05-120) | m² | 100,4596 |
| 05.130 | [POROTON-Deckenrandschale DRS](#hochbau-05-130) | m | 39,2860 |
| 05.140 | [MEA Fensterflügel dreh/kipp-Kellerfenster](#hochbau-05-140) | St | 473,3600 |
| 05.150 | [Stahlbetontreppe · je Steigung](#hochbau-05-150) | St | 110,7676 |
| 05.160 | [Ringanker d 36,5 cm](#hochbau-05-160) | m | 53,5412 |
| 05.170 | [Zugsäulen 36,5 cm · Wände](#hochbau-05-170) | m | 56,6080 |
| 05.180 | [Stahlbeton für Unter- und Oberzüge](#hochbau-05-180) | m³ | 836,8400 |
| 05.190 | [Aussparungen in Decken herstellen 0,11 m² bis 0,50 m²](#hochbau-05-190) | St | 34,1900 |
| 05.200 | [Aussparungen in Decken herstellen über 1,0 m²](#hochbau-05-200) | St | 94,7270 |
| 05.210 | [Aussparungen in Decken herstellen bis 0,10 m²](#hochbau-05-210) | St | 20,9950 |
| 06.010 | [Schlagmann T8 V.Plus · 365](#wall-schlagmann_t8_365) | m² | 155,0789 |
| 06.020 | [Schlagmann T8 V.Plus · 300](#wall-schlagmann_t8_300) | m² | 138,8170 |
| 06.030 | [Schlagmann T0,8 · 240 · Länge 373 · Dünnbettmörtel](#wall-schlagmann_t08_240) | m² | 98,4447 |
| 06.040 | [Schlagmann T0,8 · 115 · Länge 373 · Dünnbettmörtel](#wall-schlagmann_t08_115) | m² | 60,2589 |
| 06.050 | [Ziegel-Rollladenkasten, d 36,5 cm](#hochbau-06-050) | m | 155,9600 |
| 06.060 | [Ziegel-Raffstorekasten, d 36,5 cm](#hochbau-06-060) | m | 173,5600 |
| 06.070 | [Wärmedämm-Ziegelstürze, d 36,5 cm](#hochbau-06-070) | m | 66,1920 |
| 06.080 | [Ziegelstürze d 11,5 cm](#hochbau-06-080) | m | 30,6330 |
| 06.090 | [Fensterglattstrich](#hochbau-06-090) | m | 4,3834 |
| 06.100 | [Sparrenausmauerung](#hochbau-06-100) | m | 28,2500 |
| 07.010 | [Einzügiger Kamin 18 & 14](#hochbau-07-010) | psch | 3348,0000 |
| 07.020 | [Fertigfuß für 18 & 14](#hochbau-07-020) | St | 557,3000 |
| 07.030 | [Kopfpaket für 18 & 14](#hochbau-07-030) | St | 783,8000 |
| 07.040 | [Putztüren](#hochbau-07-040) | St | 100,0000 |
| 08.010 | [Schweißbahn u. Mauersperrbahn unter Wänden](#hochbau-08-010) | m² | 18,5150 |
| 08.020 | [Schweißbahn V60 S4 oder glw.](#hochbau-08-020) | m² | 15,0800 |
| 08.030 | [Sockelabdichtung für den Rohbau](#hochbau-08-030) | m | 37,8424 |
| 10.010 | [Fassadengerüst, Lastklasse 3](#hochbau-10-010) | m² | 13,2200 |
| 10.020 | [Konsolenausleger](#hochbau-10-020) | m | 10,2000 |
| 10.030 | [Dachdeckerschutznetz](#hochbau-10-030) | m | 9,5400 |
| 10.040 | [Verlängerung Vorhaltezeit Gerüstarbeiten](#hochbau-10-040) | Wo | 444,9000 |
| 11.010 | [Estrich KG 15 cm](#hochbau-11-010) | m² | 34,7294 |
| 11.020 | [Estrich EG 16 cm](#hochbau-11-020) | m² | 36,2894 |
| 11.030 | [Estrich EG 16 cm FBH](#hochbau-11-030) | m² | 40,5468 |
| 11.040 | [Estrich DG 15 cm FBH](#hochbau-11-040) | m² | 39,5068 |
| 11.050 | [Gefälleestrich Garage 9 cm](#hochbau-11-050) | m² | 31,2188 |
| 11.060 | [Garagentorschiene 5 cm](#hochbau-11-060) | m | 54,0800 |
| 12.010 | [Bauholz – Holzbalkendecke](#hochbau-12-010) | m³ | 711,3000 |
| 12.020 | [Rauschalung – Holzbalkendecke](#hochbau-12-020) | m² | 18,4560 |
| 12.030 | [Dachstuhl – Wohnhaus](#hochbau-12-030) | m³ | 781,7000 |
| 12.040 | [Nut und Federschalung – Wohnhaus](#hochbau-12-040) | m² | 27,2000 |
| 12.050 | [Tropfblech Alu Natur – Wohnhaus](#hochbau-12-050) | m | 11,9160 |
| 12.060 | [Rauschalung – Wohnhaus](#hochbau-12-060) | m² | 17,3160 |
| 12.070 | [Diffusionsoffene Unterdeckbahn – Wohnhaus](#hochbau-12-070) | m² | 5,7571 |
| 12.080 | [Konter- und Dachlattung – Wohnhaus](#hochbau-12-080) | m | 2,5760 |
| 12.090 | [Trauflüftungsgitter Alu Natur – Wohnhaus](#hochbau-12-090) | m | 4,5760 |
| 12.100 | [Ortgangbretter – Wohnhaus](#hochbau-12-100) | m | 9,0040 |
| 12.110 | [Dacheindeckung mit Tondachziegel Koramic – Wohnhaus](#hochbau-12-110) | St | 6063,2000 |
| 12.120 | [BSH Leimholz – Garage (1/2 Holzbalkendecke)](#hochbau-12-120) | m³ | 1198,7000 |
| 12.130 | [Bauholz C24 – Garage (1/2 Holzbalkendecke)](#hochbau-12-130) | m³ | 711,3000 |
| 12.140 | [Stellbretter aus Fichte – Garage](#hochbau-12-140) | m | 7,3660 |
| 12.150 | [Nut und Federschalung – Garage](#hochbau-12-150) | m² | 27,2000 |
| 12.160 | [Rauschalung – Garage](#hochbau-12-160) | m² | 17,3160 |
| 12.170 | [Tropfblech Alu Natur – Garage](#hochbau-12-170) | m | 11,9160 |
| 12.180 | [Diffusionsoffene Unterdeckbahn – Garage](#hochbau-12-180) | m² | 5,7571 |
| 12.190 | [Konter- und Dachlattung – Garage](#hochbau-12-190) | m | 2,5760 |
| 12.200 | [Trauflüftungsgitter Alu Natur – Garage](#hochbau-12-200) | m | 4,5760 |
| 12.210 | [Ortgangbretter aus Fichte – Garage](#hochbau-12-210) | m | 9,0040 |
| 12.220 | [Dacheindeckung mit Tondachziegel Koramic – Garage](#hochbau-12-220) | St | 2761,8000 |
| 12.230 | [ISOVER Integra ZKF WLG 035](#hochbau-12-230) | m² | 29,4040 |
| 12.240 | [ISOVER Vario Xtra Safe Klimamembran](#hochbau-12-240) | m² | 8,2188 |
| 12.250 | [Herstellen des luft- und dampfdichten Anschlusses](#hochbau-12-250) | m | 4,9852 |
| 12.260 | [Konterlattung 30/50 mm Sparrenunterseite](#hochbau-12-260) | m | 3,2960 |
| 13.010 | [Einhängeblech aus Titanzink](#hochbau-13-010) | m | 19,7840 |
| 13.020 | [Dachrinne aus Titanzink](#hochbau-13-020) | m | 31,7800 |
| 13.030 | [Rinnenvorkopf aus Titanzink](#hochbau-13-030) | St | 7,9600 |
| 13.040 | [Rinneneinhangstutzen aus Titanzink](#hochbau-13-040) | St | 17,1800 |
| 13.050 | [Bogen 72°, Durchmesser 100 mm](#hochbau-13-050) | St | 14,5200 |
| 13.060 | [Regenablaufrohr aus Titanzink](#hochbau-13-060) | m | 26,2950 |
| 13.070 | [Einfassen eines Kamines](#hochbau-13-070) | St | 182,4560 |
| 13.080 | [Kamin allseitig ummanteln mit Titanzink](#hochbau-13-080) | m² | 104,4400 |
| 13.090 | [Wandanschluss aus Titanzink](#hochbau-13-090) | m | 22,4760 |
| 13.100 | [Klempner Putzschiene](#hochbau-13-100) | m | 13,6600 |
| 14.010 | [Baustelleneinrichtung Pflasterarbeiten](#hochbau-14-010) | psch | 2212,0000 |
| 14.020 | [Pflastereinfassung in Beton](#hochbau-14-020) | m | 41,5288 |
| 14.030 | [Traufstreifeneinfassung in Beton](#hochbau-14-030) | m | 41,5288 |
| 14.040 | [Feinplanie für das Pflaster](#hochbau-14-040) | m² | 8,3888 |
| 14.050 | [Betonpflaster](#hochbau-14-050) | m² | 46,3140 |
| 14.060 | [Traufstreifen (Kiesstreifen)](#hochbau-14-060) | m² | 22,2882 |
| 14.070 | [Abdichtung im Sockelbereich](#hochbau-14-070) | m | 37,8424 |
| 14.080 | [Abdichtung der Türschwellen](#hochbau-14-080) | m | 80,6360 |
| – | [Erbersdobler HLZ 105 · NM IIa](#wall-erbersdobler_hlz_105) | m² | 99,8560 |
| – | [Erbersdobler HLZ 110 · NM IIa](#wall-erbersdobler_hlz_110) | m² | 85,3148 |
| – | [Erbersdobler HLZ 112 · NM IIa](#wall-erbersdobler_hlz_112) | m² | 89,2700 |
| – | [Erbersdobler HLZ 114 · NM IIa](#wall-erbersdobler_hlz_114) | m² | 134,5025 |
| – | [Schlagmann POROTON Pz-I 115 · M5](#wall-schlagmann_pzi_115_m5) | m² | 101,6260 |
| – | [Schlagmann POROTON S-Pz 175 · Dünnbettmörtel](#wall-schlagmann_spz_175) | m² | 105,2882 |
| – | [Schlagmann POROTON S-Pz 240 · Dünnbettmörtel](#wall-schlagmann_spz_240) | m² | 122,7838 |
| – | [Schlagmann POROTON S-Pz 300 · Dünnbettmörtel](#wall-schlagmann_spz_300) | m² | 147,5391 |
| – | [Schlagmann POROTON S9 · 365 · V.Plus](#wall-schlagmann_s9_365) | m² | 171,9544 |
| – | [Schlagmann Planziegel T1,2 · 115 · Dünnbettmörtel](#wall-schlagmann_t12_115) | m² | 80,0416 |
| – | [Schlagmann S9 Dryfix · 365](#wall-schlagmann_s9_dryfix_365) | m² | 172,1230 |
| – | [Schlagmann S9 Dryfix · 425](#wall-schlagmann_s9_dryfix_425) | m² | 196,5939 |
| – | [Schlagmann S9 V.Plus · 425](#wall-schlagmann_s9_425) | m² | 197,2638 |
| – | [Schlagmann T0,8 · 175 · Länge 373 · Dünnbettmörtel](#wall-schlagmann_t08_175) | m² | 79,9635 |
| – | [Schlagmann T8 V.Plus · 425](#wall-schlagmann_t8_425) | m² | 182,2176 |

<a id="hochbau-01-010"></a>

### 01.010 · Gesamtbauleitung · 2880,0000 €/psch

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Bauleitung | 40 h | 72 €/h | 2880,0000 € | Annahme |

<a id="hochbau-01-020"></a>

### 01.020 · Eingabeplanung · 1728,0000 €/psch

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Entwurfsplanung | 24 h | 72 €/h | 1728,0000 € | Annahme |

<a id="hochbau-01-030"></a>

### 01.030 · Ausführungsplanung · 3456,0000 €/psch

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Ausführungsplanung | 48 h | 72 €/h | 3456,0000 € | Annahme |

<a id="hochbau-01-040"></a>

### 01.040 · Statik- und Brandschutznachweis · 3654,0000 €/psch

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Tragwerksplanung | 32 h | 72 €/h | 2304,0000 € | Annahme |
| Sonstiges | Brandschutzkonzept Büro | 1 psch | 1350 €/psch | 1350,0000 € | Annahme |

<a id="hochbau-02-010"></a>

### 02.010 · Baustelleneinrichtung · 8034,0000 €/psch

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Montage und Räumung | 32 h | 52 €/h | 1664,0000 € | Annahme |
| Gerät | Baustellenkran | 8 Wo | 490 €/Wo | 3920,0000 € | Annahme |
| Gerät | Container | 8 Wo | 85 €/Wo | 680,0000 € | Annahme |
| Material | Baustromanschluss und Wasser | 1 psch | 850 €/psch | 850,0000 € | Annahme |
| Gerät | Transport und Einrichtung | 2 Fahrt | 460 €/Fahrt | 920,0000 € | Annahme |

<a id="hochbau-02-020"></a>

### 02.020 · Verlängerung Vorhaltezeit Baustelleneinrichtung · 723,0000 €/Wo

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Kontrolle | 1,5 h | 52 €/h | 78,0000 € | Annahme |
| Gerät | Baustellenkran | 1 Wo | 490 €/Wo | 490,0000 € | Annahme |
| Gerät | Container | 1 Wo | 85 €/Wo | 85,0000 € | Annahme |
| Gerät | Betriebsaufwand | 1 Wo | 70 €/Wo | 70,0000 € | Annahme |

<a id="hochbau-02-030"></a>

### 02.030 · Bauleistungsversicherung · 480,0000 €/psch

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Sonstiges | Bauleistungsversicherung | 1 psch | 480 €/psch | 480,0000 € | Annahme |

<a id="hochbau-03-010"></a>

### 03.010 · Oberbodenabtrag · 2,7160 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Oberboden lösen | 0,018 h | 52 €/h | 0,9360 € | Annahme |
| Gerät | Kettenbagger | 0,014 h | 86 €/h | 1,2040 € | Annahme |
| Gerät | Dumper | 0,012 h | 48 €/h | 0,5760 € | Annahme |

<a id="hochbau-03-020"></a>

### 03.020 · Geländeplanie nach Abtrag des Oberbodens · 2,1680 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Planum herstellen | 0,02 h | 52 €/h | 1,0400 € | Annahme |
| Gerät | Planierraupe | 0,012 h | 94 €/h | 1,1280 € | Annahme |

<a id="hochbau-03-030"></a>

### 03.030 · Baugrubenaushub · 5,6080 €/m³

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Boden lösen und laden | 0,045 h | 52 €/h | 2,3400 € | Annahme |
| Gerät | Kettenbagger | 0,038 h | 86 €/h | 3,2680 € | Annahme |

<a id="hochbau-03-040"></a>

### 03.040 · Oberbodeneinbau · 2,4240 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Boden auftragen | 0,027 h | 52 €/h | 1,4040 € | Annahme |
| Gerät | Radlader | 0,015 h | 68 €/h | 1,0200 € | Annahme |

<a id="hochbau-03-050"></a>

### 03.050 · Abtransport · 21,1700 €/m³

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Fahrzeit | 0,08 h | 52 €/h | 4,1600 € | Annahme |
| Gerät | Kipper | 0,08 h | 72 €/h | 5,7600 € | Annahme |
| Sonstiges | Annahmekosten unbelasteter Boden | 1,25 m³ | 9 €/m³ | 11,2500 € | Annahme |

<a id="hochbau-03-060"></a>

### 03.060 · Fundamentaushub · 15,0800 €/m³

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Fundamentaushub | 0,16 h | 52 €/h | 8,3200 € | Annahme |
| Gerät | Minibagger | 0,13 h | 52 €/h | 6,7600 € | Annahme |

<a id="hochbau-03-070"></a>

### 03.070 · Rohrgrabenaushub · 32,3000 €/m³

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Grabenaushub | 0,28 h | 52 €/h | 14,5600 € | Annahme |
| Gerät | Minibagger | 0,22 h | 52 €/h | 11,4400 € | Annahme |
| Gerät | Verbau | 0,7 m² | 9 €/m² | 6,3000 € | Annahme |

<a id="hochbau-03-080"></a>

### 03.080 · Kranstellplatz auskoffern und mit Frostschutz verfüllen · 20,5800 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Kranplanum | 0,1 h | 52 €/h | 5,2000 € | Annahme |
| Material | Frostschutz | 0,35 × (1 + 8 %) = 0,378 m³ | 35 €/m³ | 13,2300 € | Annahme |
| Gerät | Radlader | 0,025 h | 68 €/h | 1,7000 € | Annahme |
| Gerät | Rüttelplatte | 0,025 h | 18 €/h | 0,4500 € | Annahme |

<a id="hochbau-03-090"></a>

### 03.090 · Kapillarbrechende Schicht Dränage · 63,0800 €/m³

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Kies einbauen | 0,22 h | 52 €/h | 11,4400 € | Annahme |
| Material | Dränagekies | 1 × (1 + 10 %) = 1,1 m³ | 42 €/m³ | 46,2000 € | Annahme |
| Gerät | Radlader | 0,08 h | 68 €/h | 5,4400 € | Annahme |

<a id="hochbau-03-100"></a>

### 03.100 · Filtervlies & Dränagerohr · 10,6880 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Dränage verlegen | 0,08 h | 52 €/h | 4,1600 € | Annahme |
| Material | Filtervlies | 1,2 × (1 + 10 %) = 1,32 m² | 1,2 €/m² | 1,5840 € | Annahme |
| Material | Dränrohr | 1 × (1 + 3 %) = 1,03 m | 4,8 €/m | 4,9440 € | Annahme |

<a id="hochbau-04-010"></a>

### 04.010 · Kabelschutzrohr bzw. Rohrdurchführung Versorgung · 172,2000 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Durchführung einsetzen | 0,85 h | 52 €/h | 44,2000 € | Annahme |
| Material | Futterrohr mit Dichtung | 1 St | 128 €/St | 128,0000 € | Annahme |

<a id="hochbau-04-020"></a>

### 04.020 · KG DN 100-150 · 20,6250 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Rohrleitung verlegen | 0,2 h | 52 €/h | 10,4000 € | Annahme |
| Material | KG-Rohr | 1 × (1 + 5 %) = 1,05 m | 8,5 €/m | 8,9250 € | Annahme |
| Material | Formteile | 0,2 St | 6,5 €/St | 1,3000 € | Annahme |

<a id="hochbau-04-030"></a>

### 04.030 · wasserdichte Rohrdurchführungen · 348,0000 €/psch

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Rohrdurchführungen montieren | 1,5 h | 52 €/h | 78,0000 € | Annahme |
| Material | Dichteinsatz | 2 St | 135 €/St | 270,0000 € | Annahme |

<a id="hochbau-04-040"></a>

### 04.040 · Kontrollschacht · 1725,8000 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Schacht versetzen | 7 h | 52 €/h | 364,0000 € | Annahme |
| Material | Schacht mit Abdeckung | 1 St | 1130 €/St | 1130,0000 € | Annahme |
| Gerät | Bagger | 2,5 h | 86 €/h | 215,0000 € | Annahme |
| Material | Bettung | 0,4 m³ | 42 €/m³ | 16,8000 € | Annahme |

<a id="hochbau-05-010"></a>

### 05.010 · Kapillarbrechende Schicht · 63,0800 €/m³

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Kies einbauen | 0,22 h | 52 €/h | 11,4400 € | Annahme |
| Material | Dränagekies | 1 × (1 + 10 %) = 1,1 m³ | 42 €/m³ | 46,2000 € | Annahme |
| Gerät | Radlader | 0,08 h | 68 €/h | 5,4400 € | Annahme |

<a id="hochbau-05-020"></a>

### 05.020 · Trennlage aus PE-Folie, 200 µm · 1,5184 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Folie auslegen | 0,018 h | 52 €/h | 0,9360 € | Annahme |
| Material | PE-Folie 200 µm | 1 × (1 + 12 %) = 1,12 m² | 0,52 €/m² | 0,5824 € | Annahme |

<a id="hochbau-05-030"></a>

### 05.030 · Fundamentbeton C16/20 · 183,1300 €/m³

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Fundament betonieren | 0,55 h | 52 €/h | 28,6000 € | Annahme |
| Material | Beton C16/20 | 1 × (1 + 3 %) = 1,03 m³ | 136 €/m³ | 140,0800 € | Annahme |
| Gerät | Betonpumpe | 0,07 h | 185 €/h | 12,9500 € | Annahme |
| Gerät | Innenrüttler | 0,15 h | 10 €/h | 1,5000 € | Annahme |

<a id="hochbau-05-040"></a>

### 05.040 · Fundamenterder, Ringerder & Funktionserder · 17,9500 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Erder verlegen | 0,16 h | 52 €/h | 8,3200 € | Annahme |
| Material | Edelstahlband | 1 × (1 + 5 %) = 1,05 m | 7,6 €/m | 7,9800 € | Annahme |
| Material | Klemmen | 0,33 St | 5 €/St | 1,6500 € | Annahme |

<a id="hochbau-05-050"></a>

### 05.050 · Perimeterdämmung unter Bodenplatten WLG035 d 120 mm · 24,3880 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | XPS verlegen | 0,085 h | 52 €/h | 4,4200 € | Annahme |
| Material | XPS 035 120 mm | 1 × (1 + 4 %) = 1,04 m² | 19,2 €/m² | 19,9680 € | Annahme |

<a id="hochbau-05-060"></a>

### 05.060 · Perimeterdämmstreifen 120 mm stirnseitig Bodenplatte · 30,8160 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | XPS zuschneiden und fixieren | 0,18 h | 52 €/h | 9,3600 € | Annahme |
| Material | XPS 035 120 mm | 1 × (1 + 8 %) = 1,08 m² | 19,2 €/m² | 20,7360 € | Annahme |
| Material | Klebeschaum | 0,09 Dose | 8 €/Dose | 0,7200 € | Annahme |

<a id="hochbau-05-070"></a>

### 05.070 · Bodenplatte C25/30, d 25 cm · 88,4602 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Bodenplatte herstellen | 0,36 h | 52 €/h | 18,7200 € | Annahme |
| Material | Beton C25/30 | 0,25 × (1 + 3 %) = 0,2575 m³ | 148 €/m³ | 38,1100 € | Annahme |
| Material | Bewehrungsstahl | 24 × (1 + 4 %) = 24,96 kg | 1,12 €/kg | 27,9552 € | Annahme |
| Gerät | Betonpumpe | 0,015 h | 185 €/h | 2,7750 € | Annahme |
| Material | Abstandhalter | 1,5 St | 0,6 €/St | 0,9000 € | Annahme |

<a id="hochbau-05-080"></a>

### 05.080 · Bodenplatte C25/30, d 15 cm · 58,6880 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Bodenplatte herstellen | 0,3 h | 52 €/h | 15,6000 € | Annahme |
| Material | Beton C25/30 | 0,15 × (1 + 3 %) = 0,1545 m³ | 148 €/m³ | 22,8660 € | Annahme |
| Material | Bewehrungsstahl | 15 × (1 + 4 %) = 15,6 kg | 1,12 €/kg | 17,4720 € | Annahme |
| Gerät | Betonpumpe | 0,01 h | 185 €/h | 1,8500 € | Annahme |
| Material | Abstandhalter | 1,5 St | 0,6 €/St | 0,9000 € | Annahme |

<a id="hochbau-05-090"></a>

### 05.090 · Stahlbetonstützwände, 25 cm, C20/25 · 147,9129 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Stützwand herstellen | 1,05 h | 52 €/h | 54,6000 € | Annahme |
| Material | Beton C20/25 | 0,25 × (1 + 3 %) = 0,2575 m³ | 143 €/m³ | 36,8225 € | Annahme |
| Material | Bewehrungsstahl | 23 × (1 + 4 %) = 23,92 kg | 1,12 €/kg | 26,7904 € | Annahme |
| Gerät | Wandschalung | 2 m² | 13 €/m² | 26,0000 € | Annahme |
| Gerät | Betonpumpe | 0,02 h | 185 €/h | 3,7000 € | Annahme |

<a id="hochbau-05-100"></a>

### 05.100 · Perimeterdämmung 120 mm an Kellerwänden · 34,5400 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | XPS anbringen | 0,19 h | 52 €/h | 9,8800 € | Annahme |
| Material | XPS 035 120 mm | 1 × (1 + 5 %) = 1,05 m² | 19,2 €/m² | 20,1600 € | Annahme |
| Material | Dämmstoffkleber | 3 kg | 1,5 €/kg | 4,5000 € | Annahme |

<a id="hochbau-05-110"></a>

### 05.110 · Deckenplatte als Elementdecke KG, d 20 cm · 100,4596 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Elementdecke montieren und betonieren | 0,42 h | 52 €/h | 21,8400 € | Annahme |
| Material | Filigranplatte 6 cm | 1 × (1 + 2 %) = 1,02 m² | 39 €/m² | 39,7800 € | Annahme |
| Material | Beton C25/30 | 0,14 × (1 + 3 %) = 0,1442 m³ | 148 €/m³ | 21,3416 € | Annahme |
| Material | Zulagebewehrung | 10 × (1 + 4 %) = 10,4 kg | 1,12 €/kg | 11,6480 € | Annahme |
| Gerät | Unterstützung | 1 m² | 4 €/m² | 4,0000 € | Annahme |
| Gerät | Betonpumpe | 0,01 h | 185 €/h | 1,8500 € | Annahme |

<a id="hochbau-05-120"></a>

### 05.120 · Deckenplatte als Elementdecke EG, d 20 cm · 100,4596 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Elementdecke montieren und betonieren | 0,42 h | 52 €/h | 21,8400 € | Annahme |
| Material | Filigranplatte 6 cm | 1 × (1 + 2 %) = 1,02 m² | 39 €/m² | 39,7800 € | Annahme |
| Material | Beton C25/30 | 0,14 × (1 + 3 %) = 0,1442 m³ | 148 €/m³ | 21,3416 € | Annahme |
| Material | Zulagebewehrung | 10 × (1 + 4 %) = 10,4 kg | 1,12 €/kg | 11,6480 € | Annahme |
| Gerät | Unterstützung | 1 m² | 4 €/m² | 4,0000 € | Annahme |
| Gerät | Betonpumpe | 0,01 h | 185 €/h | 1,8500 € | Annahme |

<a id="hochbau-05-130"></a>

### 05.130 · POROTON-Deckenrandschale DRS · 39,2860 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Randziegel setzen | 0,22 h | 52 €/h | 11,4400 € | Annahme |
| Material | Deckenrandschale DRS | 1 × (1 + 5 %) = 1,05 m | 26 €/m | 27,3000 € | Annahme |
| Material | Mörtel | 1,3 kg | 0,42 €/kg | 0,5460 € | Annahme |

<a id="hochbau-05-140"></a>

### 05.140 · MEA Fensterflügel dreh/kipp-Kellerfenster · 473,3600 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Fenster montieren | 1,2 h | 52 €/h | 62,4000 € | Annahme |
| Material | Kellerfenster Dreh-Kipp | 1 St | 395 €/St | 395,0000 € | Annahme |
| Material | Dichtband | 4 × (1 + 5 %) = 4,2 m | 3,8 €/m | 15,9600 € | Annahme |

<a id="hochbau-05-150"></a>

### 05.150 · Stahlbetontreppe · je Steigung · 110,7676 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Schalen und betonieren | 1,15 h | 52 €/h | 59,8000 € | Annahme |
| Material | Beton C25/30 | 0,09 × (1 + 3 %) = 0,0927 m³ | 148 €/m³ | 13,7196 € | Annahme |
| Material | Bewehrungsstahl | 10 × (1 + 4 %) = 10,4 kg | 1,12 €/kg | 11,6480 € | Annahme |
| Gerät | Treppenschalung | 0,8 m² | 32 €/m² | 25,6000 € | Annahme |

<a id="hochbau-05-160"></a>

### 05.160 · Ringanker d 36,5 cm · 53,5412 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Ringanker herstellen | 0,36 h | 52 €/h | 18,7200 € | Annahme |
| Material | U-Schale | 1 × (1 + 3 %) = 1,03 m | 21 €/m | 21,6300 € | Annahme |
| Material | Beton C25/30 | 0,048 × (1 + 3 %) = 0,0494 m³ | 148 €/m³ | 7,3112 € | Annahme |
| Material | Bewehrungsstahl | 5 × (1 + 5 %) = 5,25 kg | 1,12 €/kg | 5,8800 € | Annahme |

<a id="hochbau-05-170"></a>

### 05.170 · Zugsäulen 36,5 cm · Wände · 56,6080 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Stütze herstellen | 0,43 h | 52 €/h | 22,3600 € | Annahme |
| Material | Schalstein | 1 × (1 + 3 %) = 1,03 m | 19 €/m | 19,5700 € | Annahme |
| Material | Beton C25/30 | 0,05 × (1 + 3 %) = 0,0515 m³ | 148 €/m³ | 7,6220 € | Annahme |
| Material | Bewehrungsstahl | 6 × (1 + 5 %) = 6,3 kg | 1,12 €/kg | 7,0560 € | Annahme |

<a id="hochbau-05-180"></a>

### 05.180 · Stahlbeton für Unter- und Oberzüge · 836,8400 €/m³

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Unterzüge herstellen | 6,5 h | 52 €/h | 338,0000 € | Annahme |
| Material | Beton C25/30 | 1 × (1 + 3 %) = 1,03 m³ | 148 €/m³ | 152,4400 € | Annahme |
| Material | Bewehrungsstahl | 150 × (1 + 5 %) = 157,5 kg | 1,12 €/kg | 176,4000 € | Annahme |
| Gerät | Trägerschalung | 10 m² | 17 €/m² | 170,0000 € | Annahme |

<a id="hochbau-05-190"></a>

### 05.190 · Aussparungen in Decken herstellen 0,11 m² bis 0,50 m² · 34,1900 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Aussparung schalen | 0,55 h | 52 €/h | 28,6000 € | Annahme |
| Material | Schalholz | 0,012 × (1 + 8 %) = 0,013 m³ | 430 €/m³ | 5,5900 € | Annahme |

<a id="hochbau-05-200"></a>

### 05.200 · Aussparungen in Decken herstellen über 1,0 m² · 94,7270 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Aussparung schalen | 1,5 h | 52 €/h | 78,0000 € | Annahme |
| Material | Schalholz | 0,036 × (1 + 8 %) = 0,0389 m³ | 430 €/m³ | 16,7270 € | Annahme |

<a id="hochbau-05-210"></a>

### 05.210 · Aussparungen in Decken herstellen bis 0,10 m² · 20,9950 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Aussparung schalen | 0,35 h | 52 €/h | 18,2000 € | Annahme |
| Material | Schalholz | 0,006 × (1 + 8 %) = 0,0065 m³ | 430 €/m³ | 2,7950 € | Annahme |

<a id="wall-schlagmann_t8_365"></a>

### 06.010 · Schlagmann T8 V.Plus · 365 · 155,0789 €/m²

Schlagmann T8 V.Plus · 365 herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Planziegel-aussen/T8.pdf) · Stand `0d84e13a2a929fc6f3634e70`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,6 h | 52 €/h | 31,2000 € | Annahme |
| Material | Schlagmann T8 V.Plus · 365 | 16 × (1 + 3 %) = 16,48 St | 7,381 €/St | 121,6389 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Au%C3%9Fenwandziegel/Perlitgef%C3%BCllte-POROTON%C2%AE-Planziegel-f%C3%BCr-EFH-RH-DH/POROTON%C2%AE-T8%C2%AE/c/AW_EFH_T8) |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.4–0.8 h/m² · Mittelwert

**Schlagmann T8 V.Plus · 365** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 7381 EUR / 1000 St · Fracht und Konditionen offen

<a id="wall-schlagmann_t8_300"></a>

### 06.020 · Schlagmann T8 V.Plus · 300 · 138,8170 €/m²

Schlagmann T8 V.Plus · 300 herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Planziegel-aussen/T8.pdf) · Stand `ff4799b4a2ac6a360330a782`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,55 h | 52 €/h | 28,6000 € | Annahme |
| Material | Schlagmann T8 V.Plus · 300 | 16 × (1 + 3 %) = 16,48 St | 6,552 €/St | 107,9770 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Au%C3%9Fenwandziegel/Perlitgef%C3%BCllte-POROTON%C2%AE-Planziegel-f%C3%BCr-EFH-RH-DH/POROTON%C2%AE-T8%C2%AE/c/AW_EFH_T8) |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.4–0.7 h/m² · Mittelwert

**Schlagmann T8 V.Plus · 300** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 6552 EUR / 1000 St · Fracht und Konditionen offen

<a id="wall-schlagmann_t08_240"></a>

### 06.030 · Schlagmann T0,8 · 240 · Länge 373 · Dünnbettmörtel · 98,4447 €/m²

Schlagmann T0,8 · 240 · Länge 373 · Dünnbettmörtel herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Planziegel-innen/T0-8.pdf) · Stand `a6e22f9944a8b514d8d2ba27`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,45 h | 52 €/h | 23,4000 € | Annahme |
| Material | Schlagmann T0,8 · 240 · Länge 373 · Dünnbettmörtel | 10,7 × (1 + 3 %) = 11,021 St | 6,606 €/St | 72,8047 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Innenwandziegel/POROTON%C2%AE-Planziegel-T0%2C8/c/IW_T08) |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.4–0.5 h/m² · Mittelwert

**Schlagmann T0,8 · 240 · Länge 373 · Dünnbettmörtel** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 6606 EUR / 1000 St · Fracht und Konditionen offen

<a id="wall-schlagmann_t08_115"></a>

### 06.040 · Schlagmann T0,8 · 115 · Länge 373 · Dünnbettmörtel · 60,2589 €/m²

Schlagmann T0,8 · 115 · Länge 373 · Dünnbettmörtel herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Planziegel-innen/T0-8.pdf) · Stand `d80c0cb537dadffdcba018c1`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,35 h | 52 €/h | 18,2000 € | Annahme |
| Material | Schlagmann T0,8 · 115 · Länge 373 · Dünnbettmörtel | 10,7 × (1 + 3 %) = 11,021 St | 3,613 €/St | 39,8189 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Innenwandziegel/POROTON%C2%AE-Planziegel-T0%2C8/c/IW_T08) |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.3–0.4 h/m² · Mittelwert

**Schlagmann T0,8 · 115 · Länge 373 · Dünnbettmörtel** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 3613 EUR / 1000 St · Fracht und Konditionen offen

<a id="hochbau-06-050"></a>

### 06.050 · Ziegel-Rollladenkasten, d 36,5 cm · 155,9600 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Rollladenkasten versetzen | 0,45 h | 52 €/h | 23,4000 € | Annahme |
| Material | Ziegel-Rollladenkasten 365 | 1 m | 130 €/m | 130,0000 € | Annahme |
| Gerät | Versetzgerät | 0,08 h | 32 €/h | 2,5600 € | Annahme |

<a id="hochbau-06-060"></a>

### 06.060 · Ziegel-Raffstorekasten, d 36,5 cm · 173,5600 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Raffstorekasten versetzen | 0,5 h | 52 €/h | 26,0000 € | Annahme |
| Material | Ziegel-Raffstorekasten 365 | 1 m | 145 €/m | 145,0000 € | Annahme |
| Gerät | Versetzgerät | 0,08 h | 32 €/h | 2,5600 € | Annahme |

<a id="hochbau-06-070"></a>

### 06.070 · Wärmedämm-Ziegelstürze, d 36,5 cm · 66,1920 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Sturz setzen | 0,26 h | 52 €/h | 13,5200 € | Annahme |
| Material | Wärmedämmsturz 365 | 1 m | 52 €/m | 52,0000 € | Annahme |
| Material | Mörtel | 1,6 kg | 0,42 €/kg | 0,6720 € | Annahme |

<a id="hochbau-06-080"></a>

### 06.080 · Ziegelstürze d 11,5 cm · 30,6330 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Sturz setzen | 0,18 h | 52 €/h | 9,3600 € | Annahme |
| Material | Ziegelsturz 115 | 1 m | 21 €/m | 21,0000 € | Annahme |
| Material | Mörtel | 0,65 kg | 0,42 €/kg | 0,2730 € | Annahme |

<a id="hochbau-06-090"></a>

### 06.090 · Fensterglattstrich · 4,3834 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Laibung glätten | 0,07 h | 52 €/h | 3,6400 € | Annahme |
| Material | Glattstrichmörtel | 1,2 × (1 + 5 %) = 1,26 kg | 0,59 €/kg | 0,7434 € | Annahme |

<a id="hochbau-06-100"></a>

### 06.100 · Sparrenausmauerung · 28,2500 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Ausmauern | 0,32 h | 52 €/h | 16,6400 € | Annahme |
| Material | Passziegel | 3 × (1 + 10 %) = 3,3 St | 3,2 €/St | 10,5600 € | Annahme |
| Material | Mörtel | 2,5 kg | 0,42 €/kg | 1,0500 € | Annahme |

<a id="hochbau-07-010"></a>

### 07.010 · Einzügiger Kamin 18 & 14 · 3348,0000 €/psch

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Kamin montieren | 16 h | 52 €/h | 832,0000 € | Annahme |
| Material | Kaminbausatz mit Zubehör | 1 Satz | 2320 €/Satz | 2320,0000 € | Annahme |
| Gerät | Hebezeug | 2 h | 98 €/h | 196,0000 € | Annahme |

<a id="hochbau-07-020"></a>

### 07.020 · Fertigfuß für 18 & 14 · 557,3000 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Fuß versetzen | 1,6 h | 52 €/h | 83,2000 € | Annahme |
| Material | Kaminfertigfuß | 1 St | 430 €/St | 430,0000 € | Annahme |
| Gerät | Hebezeug | 0,45 h | 98 €/h | 44,1000 € | Annahme |

<a id="hochbau-07-030"></a>

### 07.030 · Kopfpaket für 18 & 14 · 783,8000 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Kopf montieren | 2,4 h | 52 €/h | 124,8000 € | Annahme |
| Material | Kopfpaket | 1 Satz | 610 €/Satz | 610,0000 € | Annahme |
| Gerät | Hebezeug | 0,5 h | 98 €/h | 49,0000 € | Annahme |

<a id="hochbau-07-040"></a>

### 07.040 · Putztüren · 100,0000 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Putztür einsetzen | 0,5 h | 52 €/h | 26,0000 € | Annahme |
| Material | Putztür | 1 St | 74 €/St | 74,0000 € | Annahme |

<a id="hochbau-08-010"></a>

### 08.010 · Schweißbahn u. Mauersperrbahn unter Wänden · 18,5150 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Horizontalsperre herstellen | 0,15 h | 52 €/h | 7,8000 € | Annahme |
| Material | Mauersperrbahn | 1 × (1 + 15 %) = 1,15 m² | 8,9 €/m² | 10,2350 € | Annahme |
| Material | Gas | 0,15 kg | 3,2 €/kg | 0,4800 € | Annahme |

<a id="hochbau-08-020"></a>

### 08.020 · Schweißbahn V60 S4 oder glw. · 15,0800 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Schweißbahn verlegen | 0,13 h | 52 €/h | 6,7600 € | Annahme |
| Material | Bitumenbahn V60 S4 | 1 × (1 + 12 %) = 1,12 m² | 6,8 €/m² | 7,6160 € | Annahme |
| Material | Gas | 0,22 kg | 3,2 €/kg | 0,7040 € | Annahme |

<a id="hochbau-08-030"></a>

### 08.030 · Sockelabdichtung für den Rohbau · 37,8424 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Sockel abdichten | 0,36 h | 52 €/h | 18,7200 € | Annahme |
| Material | Dichtungsschlämme | 2,8 × (1 + 6 %) = 2,968 kg | 4,8 €/kg | 14,2464 € | Annahme |
| Material | Dichtband | 1 × (1 + 6 %) = 1,06 m | 4,6 €/m | 4,8760 € | Annahme |

<a id="hochbau-10-010"></a>

### 10.010 · Fassadengerüst, Lastklasse 3 · 13,2200 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Gerüst montieren und räumen | 0,16 h | 52 €/h | 8,3200 € | Annahme |
| Gerät | Fassadengerüst 4 Wochen | 1 m² | 4,9 €/m² | 4,9000 € | Annahme |

<a id="hochbau-10-020"></a>

### 10.020 · Konsolenausleger · 10,2000 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Konsolen montieren | 0,1 h | 52 €/h | 5,2000 € | Annahme |
| Gerät | Gerüstkonsolen 4 Wochen | 1 m | 5 €/m | 5,0000 € | Annahme |

<a id="hochbau-10-030"></a>

### 10.030 · Dachdeckerschutznetz · 9,5400 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Netz montieren | 0,095 h | 52 €/h | 4,9400 € | Annahme |
| Gerät | Schutznetz 4 Wochen | 1 m | 4,6 €/m | 4,6000 € | Annahme |

<a id="hochbau-10-040"></a>

### 10.040 · Verlängerung Vorhaltezeit Gerüstarbeiten · 444,9000 €/Wo

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Gerüst prüfen | 1,2 h | 52 €/h | 62,4000 € | Annahme |
| Gerät | Gerüststandzeit je Woche | 450 m² | 0,85 €/m² | 382,5000 € | Annahme |

<a id="hochbau-11-010"></a>

### 11.010 · Estrich KG 15 cm · 34,7294 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Estrichaufbau herstellen | 0,19 h | 52 €/h | 9,8800 € | Annahme |
| Material | Dämmung 90 mm | 1 × (1 + 4 %) = 1,04 m² | 11 €/m² | 11,4400 € | Annahme |
| Material | Estrichmörtel | 0,06 × (1 + 3 %) = 0,0618 m³ | 158 €/m³ | 9,7644 € | Annahme |
| Material | Trennlage | 1 × (1 + 10 %) = 1,1 m² | 0,59 €/m² | 0,6490 € | Annahme |
| Material | Randstreifen | 0,8 × (1 + 5 %) = 0,84 m | 0,65 €/m | 0,5460 € | Annahme |
| Gerät | Estrichpumpe | 0,025 h | 98 €/h | 2,4500 € | Annahme |

<a id="hochbau-11-020"></a>

### 11.020 · Estrich EG 16 cm · 36,2894 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Estrichaufbau herstellen | 0,19 h | 52 €/h | 9,8800 € | Annahme |
| Material | Dämmung 100 mm | 1 × (1 + 4 %) = 1,04 m² | 12,5 €/m² | 13,0000 € | Annahme |
| Material | Estrichmörtel | 0,06 × (1 + 3 %) = 0,0618 m³ | 158 €/m³ | 9,7644 € | Annahme |
| Material | Trennlage | 1 × (1 + 10 %) = 1,1 m² | 0,59 €/m² | 0,6490 € | Annahme |
| Material | Randstreifen | 0,8 × (1 + 5 %) = 0,84 m | 0,65 €/m | 0,5460 € | Annahme |
| Gerät | Estrichpumpe | 0,025 h | 98 €/h | 2,4500 € | Annahme |

<a id="hochbau-11-030"></a>

### 11.030 · Estrich EG 16 cm FBH · 40,5468 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Heizestrich herstellen | 0,24 h | 52 €/h | 12,4800 € | Annahme |
| Material | Dämmung 90 mm | 1 × (1 + 4 %) = 1,04 m² | 11 €/m² | 11,4400 € | Annahme |
| Material | Estrichmörtel | 0,07 × (1 + 3 %) = 0,0721 m³ | 158 €/m³ | 11,3918 € | Annahme |
| Material | Zusatzmittel | 0,25 kg | 4,4 €/kg | 1,1000 € | Annahme |
| Material | Trennlage | 1 × (1 + 10 %) = 1,1 m² | 0,59 €/m² | 0,6490 € | Annahme |
| Material | Randstreifen | 0,8 × (1 + 5 %) = 0,84 m | 0,65 €/m | 0,5460 € | Annahme |
| Gerät | Estrichpumpe | 0,03 h | 98 €/h | 2,9400 € | Annahme |

<a id="hochbau-11-040"></a>

### 11.040 · Estrich DG 15 cm FBH · 39,5068 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Heizestrich herstellen | 0,24 h | 52 €/h | 12,4800 € | Annahme |
| Material | Dämmung 80 mm | 1 × (1 + 4 %) = 1,04 m² | 10 €/m² | 10,4000 € | Annahme |
| Material | Estrichmörtel | 0,07 × (1 + 3 %) = 0,0721 m³ | 158 €/m³ | 11,3918 € | Annahme |
| Material | Zusatzmittel | 0,25 kg | 4,4 €/kg | 1,1000 € | Annahme |
| Material | Trennlage | 1 × (1 + 10 %) = 1,1 m² | 0,59 €/m² | 0,6490 € | Annahme |
| Material | Randstreifen | 0,8 × (1 + 5 %) = 0,84 m | 0,65 €/m | 0,5460 € | Annahme |
| Gerät | Estrichpumpe | 0,03 h | 98 €/h | 2,9400 € | Annahme |

<a id="hochbau-11-050"></a>

### 11.050 · Gefälleestrich Garage 9 cm · 31,2188 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Gefälle abziehen | 0,25 h | 52 €/h | 13,0000 € | Annahme |
| Material | Estrichmörtel | 0,09 × (1 + 4 %) = 0,0936 m³ | 158 €/m³ | 14,7888 € | Annahme |
| Gerät | Estrichpumpe | 0,035 h | 98 €/h | 3,4300 € | Annahme |

<a id="hochbau-11-060"></a>

### 11.060 · Garagentorschiene 5 cm · 54,0800 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Schiene einbauen | 0,32 h | 52 €/h | 16,6400 € | Annahme |
| Material | Toranschlussschiene | 1 × (1 + 4 %) = 1,04 m | 36 €/m | 37,4400 € | Annahme |

<a id="hochbau-12-010"></a>

### 12.010 · Bauholz – Holzbalkendecke · 711,3000 €/m³

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Deckenbalken abbinden und montieren | 3,2 h | 52 €/h | 166,4000 € | Annahme |
| Material | Bauholz C24 | 1 × (1 + 8 %) = 1,08 m³ | 430 €/m³ | 464,4000 € | Annahme |
| Material | Verbinder | 14 St | 2,6 €/St | 36,4000 € | Annahme |
| Gerät | Hebezeug | 0,45 h | 98 €/h | 44,1000 € | Annahme |

<a id="hochbau-12-020"></a>

### 12.020 · Rauschalung – Holzbalkendecke · 18,4560 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Schalung montieren | 0,14 h | 52 €/h | 7,2800 € | Annahme |
| Material | Rauspund | 1 × (1 + 8 %) = 1,08 m² | 10 €/m² | 10,8000 € | Annahme |
| Material | Nägel | 0,08 kg | 4,7 €/kg | 0,3760 € | Annahme |

<a id="hochbau-12-030"></a>

### 12.030 · Dachstuhl – Wohnhaus · 781,7000 €/m³

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Abbinden und aufrichten | 4 h | 52 €/h | 208,0000 € | Annahme |
| Material | Bauholz C24 | 1 × (1 + 10 %) = 1,1 m³ | 430 €/m³ | 473,0000 € | Annahme |
| Material | Verbinder | 18 St | 2,6 €/St | 46,8000 € | Annahme |
| Gerät | Hebezeug | 0,55 h | 98 €/h | 53,9000 € | Annahme |

<a id="hochbau-12-040"></a>

### 12.040 · Nut und Federschalung – Wohnhaus · 27,2000 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Sichtschalung verlegen | 0,185 h | 52 €/h | 9,6200 € | Annahme |
| Material | Nut- und Federbrett | 1 × (1 + 8 %) = 1,08 m² | 15,5 €/m² | 16,7400 € | Annahme |
| Material | Schrauben | 14 St | 0,06 €/St | 0,8400 € | Annahme |

<a id="hochbau-12-050"></a>

### 12.050 · Tropfblech Alu Natur – Wohnhaus · 11,9160 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Tropfblech montieren | 0,09 h | 52 €/h | 4,6800 € | Annahme |
| Material | Tropfblech Alu | 1 × (1 + 8 %) = 1,08 m | 6,7 €/m | 7,2360 € | Annahme |

<a id="hochbau-12-060"></a>

### 12.060 · Rauschalung – Wohnhaus · 17,3160 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Schalung verlegen | 0,12 h | 52 €/h | 6,2400 € | Annahme |
| Material | Rauspund | 1 × (1 + 7 %) = 1,07 m² | 10 €/m² | 10,7000 € | Annahme |
| Material | Nägel | 0,08 kg | 4,7 €/kg | 0,3760 € | Annahme |

<a id="hochbau-12-070"></a>

### 12.070 · Diffusionsoffene Unterdeckbahn – Wohnhaus · 5,7571 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Bahn verlegen | 0,045 h | 52 €/h | 2,3400 € | Annahme |
| Material | Unterdeckbahn | 1 × (1 + 12 %) = 1,12 m² | 2,6 €/m² | 2,9120 € | Annahme |
| Material | Klebeband | 0,65 × (1 + 5 %) = 0,6825 m | 0,74 €/m | 0,5051 € | Annahme |

<a id="hochbau-12-080"></a>

### 12.080 · Konter- und Dachlattung – Wohnhaus · 2,5760 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Lattung anbringen | 0,024 h | 52 €/h | 1,2480 € | Annahme |
| Material | Dachlatte | 1 × (1 + 8 %) = 1,08 m | 1,1 €/m | 1,1880 € | Annahme |
| Material | Nägel | 2 St | 0,07 €/St | 0,1400 € | Annahme |

<a id="hochbau-12-090"></a>

### 12.090 · Trauflüftungsgitter Alu Natur – Wohnhaus · 4,5760 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Lüftungsgitter montieren | 0,045 h | 52 €/h | 2,3400 € | Annahme |
| Material | Traufgitter | 1 × (1 + 4 %) = 1,04 m | 2,15 €/m | 2,2360 € | Annahme |

<a id="hochbau-12-100"></a>

### 12.100 · Ortgangbretter – Wohnhaus · 9,0040 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Ortgang befestigen | 0,088 h | 52 €/h | 4,5760 € | Annahme |
| Material | Ortgangbrett | 1 × (1 + 8 %) = 1,08 m | 4,1 €/m | 4,4280 € | Annahme |

<a id="hochbau-12-110"></a>

### 12.110 · Dacheindeckung mit Tondachziegel Koramic – Wohnhaus · 6063,2000 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Dach decken · Ansatz 175 m² | 42 h | 52 €/h | 2184,0000 € | Annahme |
| Material | Tondachziegel | 2100 × (1 + 4 %) = 2184 St | 1,55 €/St | 3385,2000 € | Annahme |
| Material | First und Formziegel | 38 St | 8 €/St | 304,0000 € | Annahme |
| Gerät | Dachaufzug | 2 Tag | 95 €/Tag | 190,0000 € | Annahme |

<a id="hochbau-12-120"></a>

### 12.120 · BSH Leimholz – Garage (1/2 Holzbalkendecke) · 1198,7000 €/m³

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Leimholz montieren | 3,5 h | 52 €/h | 182,0000 € | Annahme |
| Material | Brettschichtholz | 1 × (1 + 6 %) = 1,06 m³ | 860 €/m³ | 911,6000 € | Annahme |
| Material | Verbinder | 16 St | 3,2 €/St | 51,2000 € | Annahme |
| Gerät | Hebezeug | 0,55 h | 98 €/h | 53,9000 € | Annahme |

<a id="hochbau-12-130"></a>

### 12.130 · Bauholz C24 – Garage (1/2 Holzbalkendecke) · 711,3000 €/m³

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Deckenbalken abbinden und montieren | 3,2 h | 52 €/h | 166,4000 € | Annahme |
| Material | Bauholz C24 | 1 × (1 + 8 %) = 1,08 m³ | 430 €/m³ | 464,4000 € | Annahme |
| Material | Verbinder | 14 St | 2,6 €/St | 36,4000 € | Annahme |
| Gerät | Hebezeug | 0,45 h | 98 €/h | 44,1000 € | Annahme |

<a id="hochbau-12-140"></a>

### 12.140 · Stellbretter aus Fichte – Garage · 7,3660 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Stellbrett einpassen | 0,07 h | 52 €/h | 3,6400 € | Annahme |
| Material | Fichtenbrett | 1 × (1 + 8 %) = 1,08 m | 3,45 €/m | 3,7260 € | Annahme |

<a id="hochbau-12-150"></a>

### 12.150 · Nut und Federschalung – Garage · 27,2000 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Sichtschalung verlegen | 0,185 h | 52 €/h | 9,6200 € | Annahme |
| Material | Nut- und Federbrett | 1 × (1 + 8 %) = 1,08 m² | 15,5 €/m² | 16,7400 € | Annahme |
| Material | Schrauben | 14 St | 0,06 €/St | 0,8400 € | Annahme |

<a id="hochbau-12-160"></a>

### 12.160 · Rauschalung – Garage · 17,3160 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Schalung verlegen | 0,12 h | 52 €/h | 6,2400 € | Annahme |
| Material | Rauspund | 1 × (1 + 7 %) = 1,07 m² | 10 €/m² | 10,7000 € | Annahme |
| Material | Nägel | 0,08 kg | 4,7 €/kg | 0,3760 € | Annahme |

<a id="hochbau-12-170"></a>

### 12.170 · Tropfblech Alu Natur – Garage · 11,9160 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Tropfblech montieren | 0,09 h | 52 €/h | 4,6800 € | Annahme |
| Material | Tropfblech Alu | 1 × (1 + 8 %) = 1,08 m | 6,7 €/m | 7,2360 € | Annahme |

<a id="hochbau-12-180"></a>

### 12.180 · Diffusionsoffene Unterdeckbahn – Garage · 5,7571 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Bahn verlegen | 0,045 h | 52 €/h | 2,3400 € | Annahme |
| Material | Unterdeckbahn | 1 × (1 + 12 %) = 1,12 m² | 2,6 €/m² | 2,9120 € | Annahme |
| Material | Klebeband | 0,65 × (1 + 5 %) = 0,6825 m | 0,74 €/m | 0,5051 € | Annahme |

<a id="hochbau-12-190"></a>

### 12.190 · Konter- und Dachlattung – Garage · 2,5760 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Lattung anbringen | 0,024 h | 52 €/h | 1,2480 € | Annahme |
| Material | Dachlatte | 1 × (1 + 8 %) = 1,08 m | 1,1 €/m | 1,1880 € | Annahme |
| Material | Nägel | 2 St | 0,07 €/St | 0,1400 € | Annahme |

<a id="hochbau-12-200"></a>

### 12.200 · Trauflüftungsgitter Alu Natur – Garage · 4,5760 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Lüftungsgitter montieren | 0,045 h | 52 €/h | 2,3400 € | Annahme |
| Material | Traufgitter | 1 × (1 + 4 %) = 1,04 m | 2,15 €/m | 2,2360 € | Annahme |

<a id="hochbau-12-210"></a>

### 12.210 · Ortgangbretter aus Fichte – Garage · 9,0040 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Ortgang befestigen | 0,088 h | 52 €/h | 4,5760 € | Annahme |
| Material | Ortgangbrett | 1 × (1 + 8 %) = 1,08 m | 4,1 €/m | 4,4280 € | Annahme |

<a id="hochbau-12-220"></a>

### 12.220 · Dacheindeckung mit Tondachziegel Koramic – Garage · 2761,8000 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Dach decken · Ansatz 75 m² | 20 h | 52 €/h | 1040,0000 € | Annahme |
| Material | Tondachziegel | 900 × (1 + 4 %) = 936 St | 1,55 €/St | 1450,8000 € | Annahme |
| Material | First und Formziegel | 22 St | 8 €/St | 176,0000 € | Annahme |
| Gerät | Dachaufzug | 1 Tag | 95 €/Tag | 95,0000 € | Annahme |

<a id="hochbau-12-230"></a>

### 12.230 · ISOVER Integra ZKF WLG 035 · 29,4040 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Dämmung einpassen | 0,17 h | 52 €/h | 8,8400 € | Annahme |
| Material | Klemmfilz WLG 035 | 1 × (1 + 6 %) = 1,06 m² | 19,4 €/m² | 20,5640 € | Annahme |

<a id="hochbau-12-240"></a>

### 12.240 · ISOVER Vario Xtra Safe Klimamembran · 8,2188 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Luftdichtheitsebene verlegen | 0,065 h | 52 €/h | 3,3800 € | Annahme |
| Material | Klimamembran | 1 × (1 + 12 %) = 1,12 m² | 3,8 €/m² | 4,2560 € | Annahme |
| Material | Klebeband | 0,75 × (1 + 5 %) = 0,7875 m | 0,74 €/m | 0,5828 € | Annahme |

<a id="hochbau-12-250"></a>

### 12.250 · Herstellen des luft- und dampfdichten Anschlusses · 4,9852 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Anschluss abdichten | 0,065 h | 52 €/h | 3,3800 € | Annahme |
| Material | Dichtkleber | 0,08 × (1 + 8 %) = 0,0864 Kartusche | 9,5 €/Kartusche | 0,8208 € | Annahme |
| Material | Klebeband | 1 × (1 + 6 %) = 1,06 m | 0,74 €/m | 0,7844 € | Annahme |

<a id="hochbau-12-260"></a>

### 12.260 · Konterlattung 30/50 mm Sparrenunterseite · 3,2960 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Lattung befestigen | 0,035 h | 52 €/h | 1,8200 € | Annahme |
| Material | Latte 30/50 | 1 × (1 + 8 %) = 1,08 m | 1,2 €/m | 1,2960 € | Annahme |
| Material | Schrauben | 2 St | 0,09 €/St | 0,1800 € | Annahme |

<a id="hochbau-13-010"></a>

### 13.010 · Einhängeblech aus Titanzink · 19,7840 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Blech kanten und montieren | 0,15 h | 52 €/h | 7,8000 € | Annahme |
| Material | Einhängeblech Titanzink | 1 × (1 + 7 %) = 1,07 m | 11,2 €/m | 11,9840 € | Annahme |

<a id="hochbau-13-020"></a>

### 13.020 · Dachrinne aus Titanzink · 31,7800 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Rinne einbauen | 0,22 h | 52 €/h | 11,4400 € | Annahme |
| Material | Zinkrinne | 1 × (1 + 5 %) = 1,05 m | 14,8 €/m | 15,5400 € | Annahme |
| Material | Rinnenhalter | 1,5 St | 3,2 €/St | 4,8000 € | Annahme |

<a id="hochbau-13-030"></a>

### 13.030 · Rinnenvorkopf aus Titanzink · 7,9600 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Endstück montieren | 0,08 h | 52 €/h | 4,1600 € | Annahme |
| Material | Rinnenvorkopf | 1 St | 3,8 €/St | 3,8000 € | Annahme |

<a id="hochbau-13-040"></a>

### 13.040 · Rinneneinhangstutzen aus Titanzink · 17,1800 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Stutzen einlöten | 0,14 h | 52 €/h | 7,2800 € | Annahme |
| Material | Einhangstutzen | 1 St | 9,9 €/St | 9,9000 € | Annahme |

<a id="hochbau-13-050"></a>

### 13.050 · Bogen 72°, Durchmesser 100 mm · 14,5200 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Bogen montieren | 0,085 h | 52 €/h | 4,4200 € | Annahme |
| Material | Zinkbogen DN 100 | 1 St | 10,1 €/St | 10,1000 € | Annahme |

<a id="hochbau-13-060"></a>

### 13.060 · Regenablaufrohr aus Titanzink · 26,2950 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Fallrohr montieren | 0,18 h | 52 €/h | 9,3600 € | Annahme |
| Material | Zinkfallrohr | 1 × (1 + 5 %) = 1,05 m | 13,5 €/m | 14,1750 € | Annahme |
| Material | Schelle | 0,6 St | 4,6 €/St | 2,7600 € | Annahme |

<a id="hochbau-13-070"></a>

### 13.070 · Einfassen eines Kamines · 182,4560 €/St

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Kamin einfassen | 1,8 h | 52 €/h | 93,6000 € | Annahme |
| Material | Titanzinkblech | 1,4 × (1 + 12 %) = 1,568 m² | 42 €/m² | 65,8560 € | Annahme |
| Material | Anschlussmaterial | 1 Satz | 23 €/Satz | 23,0000 € | Annahme |

<a id="hochbau-13-080"></a>

### 13.080 · Kamin allseitig ummanteln mit Titanzink · 104,4400 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Kamin verkleiden | 0,82 h | 52 €/h | 42,6400 € | Annahme |
| Material | Titanzinkblech | 1 × (1 + 15 %) = 1,15 m² | 42 €/m² | 48,3000 € | Annahme |
| Material | Unterkonstruktion | 1 m² | 13,5 €/m² | 13,5000 € | Annahme |

<a id="hochbau-13-090"></a>

### 13.090 · Wandanschluss aus Titanzink · 22,4760 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Anschluss montieren | 0,21 h | 52 €/h | 10,9200 € | Annahme |
| Material | Zinkanschlussblech | 1 × (1 + 7 %) = 1,07 m | 10,8 €/m | 11,5560 € | Annahme |

<a id="hochbau-13-100"></a>

### 13.100 · Klempner Putzschiene · 13,6600 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Putzschiene anbringen | 0,12 h | 52 €/h | 6,2400 € | Annahme |
| Material | Putzschiene Titanzink | 1 × (1 + 6 %) = 1,06 m | 7 €/m | 7,4200 € | Annahme |

<a id="hochbau-14-010"></a>

### 14.010 · Baustelleneinrichtung Pflasterarbeiten · 2212,0000 €/psch

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | An- und Abtransport | 16 h | 52 €/h | 832,0000 € | Annahme |
| Gerät | Tieflader | 2 Fahrt | 460 €/Fahrt | 920,0000 € | Annahme |
| Gerät | Kleingeräte | 5 Tag | 92 €/Tag | 460,0000 € | Annahme |

<a id="hochbau-14-020"></a>

### 14.020 · Pflastereinfassung in Beton · 41,5288 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Einfassung setzen | 0,32 h | 52 €/h | 16,6400 € | Annahme |
| Material | Randstein | 1 × (1 + 4 %) = 1,04 m | 15 €/m | 15,6000 € | Annahme |
| Material | Beton C16/20 | 0,065 × (1 + 5 %) = 0,0683 m³ | 136 €/m³ | 9,2888 € | Annahme |

<a id="hochbau-14-030"></a>

### 14.030 · Traufstreifeneinfassung in Beton · 41,5288 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Einfassung setzen | 0,32 h | 52 €/h | 16,6400 € | Annahme |
| Material | Randstein | 1 × (1 + 4 %) = 1,04 m | 15 €/m | 15,6000 € | Annahme |
| Material | Beton C16/20 | 0,065 × (1 + 5 %) = 0,0683 m³ | 136 €/m³ | 9,2888 € | Annahme |

<a id="hochbau-14-040"></a>

### 14.040 · Feinplanie für das Pflaster · 8,3888 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Planie einbauen | 0,095 h | 52 €/h | 4,9400 € | Annahme |
| Material | Splitt | 0,045 × (1 + 8 %) = 0,0486 m³ | 58 €/m³ | 2,8188 € | Annahme |
| Gerät | Rüttelplatte | 0,035 h | 18 €/h | 0,6300 € | Annahme |

<a id="hochbau-14-050"></a>

### 14.050 · Betonpflaster · 46,3140 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Pflaster verlegen | 0,36 h | 52 €/h | 18,7200 € | Annahme |
| Material | Betonpflaster | 1 × (1 + 5 %) = 1,05 m² | 25 €/m² | 26,2500 € | Annahme |
| Material | Fugensand | 4 × (1 + 5 %) = 4,2 kg | 0,17 €/kg | 0,7140 € | Annahme |
| Gerät | Rüttelplatte | 0,035 h | 18 €/h | 0,6300 € | Annahme |

<a id="hochbau-14-060"></a>

### 14.060 · Traufstreifen (Kiesstreifen) · 22,2882 €/m²

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Kiesstreifen herstellen | 0,19 h | 52 €/h | 9,8800 € | Annahme |
| Material | Filtervlies | 1,25 × (1 + 5 %) = 1,3125 m² | 1,2 €/m² | 1,5750 € | Annahme |
| Material | Zierkies | 0,14 × (1 + 6 %) = 0,1484 m³ | 73 €/m³ | 10,8332 € | Annahme |

<a id="hochbau-14-070"></a>

### 14.070 · Abdichtung im Sockelbereich · 37,8424 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Sockel abdichten | 0,36 h | 52 €/h | 18,7200 € | Annahme |
| Material | Dichtungsschlämme | 2,8 × (1 + 6 %) = 2,968 kg | 4,8 €/kg | 14,2464 € | Annahme |
| Material | Dichtband | 1 × (1 + 6 %) = 1,06 m | 4,6 €/m | 4,8760 € | Annahme |

<a id="hochbau-14-080"></a>

### 14.080 · Abdichtung der Türschwellen · 80,6360 €/m

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Türanschluss abdichten | 0,85 h | 52 €/h | 44,2000 € | Annahme |
| Material | Flüssigkunststoff | 1,6 × (1 + 8 %) = 1,728 kg | 19 €/kg | 32,8320 € | Annahme |
| Material | Armierungsvlies | 0,5 × (1 + 6 %) = 0,53 m² | 6,8 €/m² | 3,6040 € | Annahme |

<a id="wall-erbersdobler_hlz_105"></a>

### – · Erbersdobler HLZ 105 · NM IIa · 99,8560 €/m²

Erbersdobler HLZ 105 · NM IIa herstellen. Mörtel gesondert kalkuliert. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.erbersdobler-ziegel.de/fileadmin/user_upload/downloads/datenblaetter/hlz_block_kleinformate_1.pdf) · Stand `aa8e4050e492fe6b8fbdac0a`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,66 h | 52 €/h | 34,3200 € | Annahme |
| Material | Erbersdobler HLZ 105 · NM IIa | 50 × (1 + 3 %) = 51,5 St | 1,12 €/St | 57,6800 € | Annahme |
| Material | Normalmörtel NM IIa | 0,02875 m³ | 195 €/m³ | 5,6160 € | Annahme |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.66–0.66 h/m² · Mittelwert

**Erbersdobler HLZ 105 · NM IIa** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt

**Normalmörtel NM IIa** · 0.25 m³/m³ × 115 mm ÷ 1000

<a id="wall-erbersdobler_hlz_110"></a>

### – · Erbersdobler HLZ 110 · NM IIa · 85,3148 €/m²

Erbersdobler HLZ 110 · NM IIa herstellen. Mörtel gesondert kalkuliert. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.erbersdobler-ziegel.de/fileadmin/user_upload/downloads/datenblaetter/hlz_block_kleinformate_1.pdf) · Stand `38ac3a3bc58647325d855f04`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,58 h | 52 €/h | 30,1600 € | Annahme |
| Material | Erbersdobler HLZ 110 · NM IIa | 32 × (1 + 3 %) = 32,96 St | 1,48 €/St | 48,7808 € | Annahme |
| Material | Normalmörtel NM IIa | 0,02116 m³ | 195 €/m³ | 4,1340 € | Annahme |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.58–0.58 h/m² · Mittelwert

**Erbersdobler HLZ 110 · NM IIa** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt

**Normalmörtel NM IIa** · 0.184 m³/m³ × 115 mm ÷ 1000

<a id="wall-erbersdobler_hlz_112"></a>

### – · Erbersdobler HLZ 112 · NM IIa · 89,2700 €/m²

Erbersdobler HLZ 112 · NM IIa herstellen. Mörtel gesondert kalkuliert. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.erbersdobler-ziegel.de/fileadmin/user_upload/downloads/datenblaetter/hlz_block_kleinformate_1.pdf) · Stand `d96364d0ce3183fea1fd2ad4`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,58 h | 52 €/h | 30,1600 € | Annahme |
| Material | Erbersdobler HLZ 112 · NM IIa | 32 × (1 + 3 %) = 32,96 St | 1,6 €/St | 52,7360 € | Annahme |
| Material | Normalmörtel NM IIa | 0,02116 m³ | 195 €/m³ | 4,1340 € | Annahme |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.58–0.58 h/m² · Mittelwert

**Erbersdobler HLZ 112 · NM IIa** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt

**Normalmörtel NM IIa** · 0.184 m³/m³ × 115 mm ÷ 1000

<a id="wall-erbersdobler_hlz_114"></a>

### – · Erbersdobler HLZ 114 · NM IIa · 134,5025 €/m²

Erbersdobler HLZ 114 · NM IIa herstellen. Mörtel gesondert kalkuliert. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.erbersdobler-ziegel.de/fileadmin/user_upload/downloads/datenblaetter/hlz_block_kleinformate_1.pdf) · Stand `ad1bea0af1f7889b47585862`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,66 h | 52 €/h | 34,3200 € | Annahme |
| Material | Erbersdobler HLZ 114 · NM IIa | 50 × (1 + 3 %) = 51,5 St | 1,65 €/St | 84,9750 € | Annahme |
| Material | Normalmörtel NM IIa | 0,0665 m³ | 195 €/m³ | 12,9675 € | Annahme |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.66–0.66 h/m² · Mittelwert

**Erbersdobler HLZ 114 · NM IIa** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt

**Normalmörtel NM IIa** · 0.38 m³/m³ × 175 mm ÷ 1000

<a id="wall-schlagmann_pzi_115_m5"></a>

### – · Schlagmann POROTON Pz-I 115 · M5 · 101,6260 €/m²

Schlagmann POROTON Pz-I 115 · M5 herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Schallschutz/Pz-I.pdf) · Stand `56290ea95681749e5f352b17`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern inkl. Verfüllen | 0,55 h | 52 €/h | 28,6000 € | Annahme |
| Material | Schlagmann POROTON Pz-I 115 · M5 | 8 × (1 + 3 %) = 8,24 St | 6,65 €/St | 54,7960 € | Annahme |
| Material | Verfüllmörtel M5 | 0,082 m³ | 195 €/m³ | 15,9900 € | Annahme |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern inkl. Verfüllen** · Hersteller 0.5–0.6 h/m² · Mittelwert

**Schlagmann POROTON Pz-I 115 · M5** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt

**Verfüllmörtel M5** · 82 Liter/m² laut Hersteller ÷ 1000

<a id="wall-schlagmann_spz_175"></a>

### – · Schlagmann POROTON S-Pz 175 · Dünnbettmörtel · 105,2882 €/m²

Schlagmann POROTON S-Pz 175 · Dünnbettmörtel herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Schallschutz/S-Pz.pdf) · Stand `7356f0671da701cd8328f5bc`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern inkl. Verfüllen | 0,55 h | 52 €/h | 28,6000 € | Annahme |
| Material | Schlagmann POROTON S-Pz 175 · Dünnbettmörtel | 10,7 × (1 + 3 %) = 11,021 St | 5,63 €/St | 62,0482 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Schallschutzziegel/POROTON%C2%AE-S-Pz%C2%AE/c/SSZ_PZ) |
| Material | Füllbeton C20/25 | 0,08 m³ | 155 €/m³ | 12,4000 € | Annahme |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern inkl. Verfüllen** · Hersteller 0.5–0.6 h/m² · Mittelwert

**Schlagmann POROTON S-Pz 175 · Dünnbettmörtel** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 5630 EUR / 1000 St · Fracht und Konditionen offen

**Füllbeton C20/25** · 80 Liter/m² laut Hersteller ÷ 1000

<a id="wall-schlagmann_spz_240"></a>

### – · Schlagmann POROTON S-Pz 240 · Dünnbettmörtel · 122,7838 €/m²

Schlagmann POROTON S-Pz 240 · Dünnbettmörtel herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Schallschutz/S-Pz.pdf) · Stand `0467e55708b11b7cfb3c85d9`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern inkl. Verfüllen | 0,6 h | 52 €/h | 31,2000 € | Annahme |
| Material | Schlagmann POROTON S-Pz 240 · Dünnbettmörtel | 10,7 × (1 + 3 %) = 11,021 St | 6,419 €/St | 70,7438 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Schallschutzziegel/POROTON%C2%AE-S-Pz%C2%AE/c/SSZ_PZ) |
| Material | Füllbeton C20/25 | 0,12 m³ | 155 €/m³ | 18,6000 € | Annahme |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern inkl. Verfüllen** · Hersteller 0.55–0.65 h/m² · Mittelwert

**Schlagmann POROTON S-Pz 240 · Dünnbettmörtel** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 6419 EUR / 1000 St · Fracht und Konditionen offen

**Füllbeton C20/25** · 120 Liter/m² laut Hersteller ÷ 1000

<a id="wall-schlagmann_spz_300"></a>

### – · Schlagmann POROTON S-Pz 300 · Dünnbettmörtel · 147,5391 €/m²

Schlagmann POROTON S-Pz 300 · Dünnbettmörtel herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Schallschutz/S-Pz.pdf) · Stand `883829c68f873eb6fb2dc68d`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern inkl. Verfüllen | 0,65 h | 52 €/h | 33,8000 € | Annahme |
| Material | Schlagmann POROTON S-Pz 300 · Dünnbettmörtel | 10,7 × (1 + 3 %) = 11,021 St | 8,148 €/St | 89,7991 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Schallschutzziegel/POROTON%C2%AE-S-Pz%C2%AE/c/SSZ_PZ) |
| Material | Füllbeton C20/25 | 0,14 m³ | 155 €/m³ | 21,7000 € | Annahme |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern inkl. Verfüllen** · Hersteller 0.6–0.7 h/m² · Mittelwert

**Schlagmann POROTON S-Pz 300 · Dünnbettmörtel** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 8148 EUR / 1000 St · Fracht und Konditionen offen

**Füllbeton C20/25** · 140 Liter/m² laut Hersteller ÷ 1000

<a id="wall-schlagmann_s9_365"></a>

### – · Schlagmann POROTON S9 · 365 · V.Plus · 171,9544 €/m²

Schlagmann POROTON S9 · 365 · V.Plus herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Planziegel-aussen/S9.pdf) · Stand `968f0eff150a271ee954ade7`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,6 h | 52 €/h | 31,2000 € | Annahme |
| Material | Schlagmann POROTON S9 · 365 · V.Plus | 16 × (1 + 3 %) = 16,48 St | 8,405 €/St | 138,5144 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Au%C3%9Fenwandziegel/Perlitgef%C3%BCllte-POROTON%C2%AE-Planziegel-f%C3%BCr-Objektbau/POROTON%C2%AE-S9%C2%AE/c/AW_OB_S9) |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.4–0.8 h/m² · Mittelwert

**Schlagmann POROTON S9 · 365 · V.Plus** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 8405 EUR / 1000 St · Fracht und Konditionen offen

<a id="wall-schlagmann_t12_115"></a>

### – · Schlagmann Planziegel T1,2 · 115 · Dünnbettmörtel · 80,0416 €/m²

Schlagmann Planziegel T1,2 · 115 · Dünnbettmörtel herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Planziegel-innen/T1-2.pdf) · Stand `e009a9f6b098dfbc1844c6c0`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,35 h | 52 €/h | 18,2000 € | Annahme |
| Material | Schlagmann Planziegel T1,2 · 115 · Dünnbettmörtel | 10,7 × (1 + 3 %) = 11,021 St | 5,408 €/St | 59,6016 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Innenwandziegel/POROTON%C2%AE-Planziegel-T1%2C2/c/IW_T12) |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.3–0.4 h/m² · Mittelwert

**Schlagmann Planziegel T1,2 · 115 · Dünnbettmörtel** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 5408 EUR / 1000 St · Fracht und Konditionen offen

<a id="wall-schlagmann_s9_dryfix_365"></a>

### – · Schlagmann S9 Dryfix · 365 · 172,1230 €/m²

Schlagmann S9 Dryfix · 365 herstellen. Kleber im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Dryfix/Dryfix-S9.pdf) · Stand `0fc14e65973e9959e2866699`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,55 h | 52 €/h | 28,6000 € | Annahme |
| Material | Schlagmann S9 Dryfix · 365 | 16 × (1 + 3 %) = 16,48 St | 8,573 €/St | 141,2830 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Au%C3%9Fenwandziegel/Perlitgef%C3%BCllte-POROTON%C2%AE-Planziegel-f%C3%BCr-Objektbau/POROTON%C2%AE-S9%C2%AE/c/AW_OB_S9) |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.35–0.75 h/m² · Mittelwert

**Schlagmann S9 Dryfix · 365** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 8573 EUR / 1000 St · Fracht und Konditionen offen

<a id="wall-schlagmann_s9_dryfix_425"></a>

### – · Schlagmann S9 Dryfix · 425 · 196,5939 €/m²

Schlagmann S9 Dryfix · 425 herstellen. Kleber im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Dryfix/Dryfix-S9.pdf) · Stand `6fecf985016c5b578209c092`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,575 h | 52 €/h | 29,9000 € | Annahme |
| Material | Schlagmann S9 Dryfix · 425 | 16 × (1 + 3 %) = 16,48 St | 9,979 €/St | 164,4539 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Au%C3%9Fenwandziegel/Perlitgef%C3%BCllte-POROTON%C2%AE-Planziegel-f%C3%BCr-Objektbau/POROTON%C2%AE-S9%C2%AE/c/AW_OB_S9) |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.35–0.8 h/m² · Mittelwert

**Schlagmann S9 Dryfix · 425** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 9979 EUR / 1000 St · Fracht und Konditionen offen

<a id="wall-schlagmann_s9_425"></a>

### – · Schlagmann S9 V.Plus · 425 · 197,2638 €/m²

Schlagmann S9 V.Plus · 425 herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Planziegel-aussen/S9.pdf) · Stand `476a4604f3cfe5785205c5dd`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,65 h | 52 €/h | 33,8000 € | Annahme |
| Material | Schlagmann S9 V.Plus · 425 | 16 × (1 + 3 %) = 16,48 St | 9,783 €/St | 161,2238 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Au%C3%9Fenwandziegel/Perlitgef%C3%BCllte-POROTON%C2%AE-Planziegel-f%C3%BCr-Objektbau/POROTON%C2%AE-S9%C2%AE/c/AW_OB_S9) |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.4–0.9 h/m² · Mittelwert

**Schlagmann S9 V.Plus · 425** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 9783 EUR / 1000 St · Fracht und Konditionen offen

<a id="wall-schlagmann_t08_175"></a>

### – · Schlagmann T0,8 · 175 · Länge 373 · Dünnbettmörtel · 79,9635 €/m²

Schlagmann T0,8 · 175 · Länge 373 · Dünnbettmörtel herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Planziegel-innen/T0-8.pdf) · Stand `bfa59d4957be4c0c89c1c96c`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,4 h | 52 €/h | 20,8000 € | Annahme |
| Material | Schlagmann T0,8 · 175 · Länge 373 · Dünnbettmörtel | 10,7 × (1 + 3 %) = 11,021 St | 5,165 €/St | 56,9235 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Innenwandziegel/POROTON%C2%AE-Planziegel-T0%2C8/c/IW_T08) |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.3–0.5 h/m² · Mittelwert

**Schlagmann T0,8 · 175 · Länge 373 · Dünnbettmörtel** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 5165 EUR / 1000 St · Fracht und Konditionen offen

<a id="wall-schlagmann_t8_425"></a>

### – · Schlagmann T8 V.Plus · 425 · 182,2176 €/m²

Schlagmann T8 V.Plus · 425 herstellen. Dünnbettmörtel im Lieferumfang. Ohne Putz, Anschlüsse und gesonderte Nebenleistungen. [Technische Quelle](https://www.schlagmann.de/media/upload/service/datenblaetter/Planziegel-aussen/T8.pdf) · Stand `1f1dd05eaffa585cdd3085cd`

| Kostenart | Ressource | Verbrauch × Zugabe | Satz | Betrag | Preisbasis |
|---|---|---:|---:|---:|---|
| Lohn | Mauern | 0,65 h | 52 €/h | 33,8000 € | Annahme |
| Material | Schlagmann T8 V.Plus · 425 | 16 × (1 + 3 %) = 16,48 St | 8,87 €/St | 146,1776 € | [Liste](https://shop.schlagmann.de/schlagmannDE/de/EUR/POROTON%C2%AE-Au%C3%9Fenwandziegel/Perlitgef%C3%BCllte-POROTON%C2%AE-Planziegel-f%C3%BCr-EFH-RH-DH/POROTON%C2%AE-T8%C2%AE/c/AW_EFH_T8) |
| Gerät | Steinsäge und Kleingeräte | 0,08 h | 28 €/h | 2,2400 € | Annahme |

**Mauern** · Hersteller 0.4–0.9 h/m² · Mittelwert

**Schlagmann T8 V.Plus · 425** · Stück je m² laut Datenblatt · Bruchzuschlag geschätzt · Herstellerliste 8870 EUR / 1000 St · Fracht und Konditionen offen
