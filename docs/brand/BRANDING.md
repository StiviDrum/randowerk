<!-- claude: 2026-11-28 – Randowerk-Identität, im Familiensystem von Zeitwerk, Läutwerk und Heizwerk. Nur Dateien im Projektordner, nichts in HA, kein Repo. -->
# Randowerk – Identität

**Claim:** *Randowerk würfelt, Läutwerk läutet.*

Randowerk ist das Randomizer-Plugin für Home Assistant: Es zieht aus Listen zufällige Werte und übergibt sie an andere Integrationen, z. B. als Variable an Läutwerk-Regeln.

## Familienprinzip
Wie bei den drei Schwesterprojekten ist das Logo **dasselbe Zahnrad** (12 Zähne, identischer Pfad, Lochradius 138) mit **dunkler Scheibe** (`#141417`, r 139) und einem **weißen Symbol** (`#f5f5f7`) darin. Wortmarke **Inter Bold 190 px, Laufweite −4**, eine Farbe, Position x 540 / y 318.

| Projekt | Zahnrad | Symbol |
|---|---|---|
| Zeitwerk | Blau `#6fa8ff`, zwei orange Sektoren | Zeigeruhr |
| Läutwerk | Orange `#ff8b4a` | Glocke mit blauen Klangbögen |
| Heizwerk | Orange `#ff8b4a`, zwei blaue Sektoren | Flamme |
| **Randowerk** | **Blau `#6fa8ff`, drei orange Sektoren in unterschiedlicher Breite** | **Gekippter Würfel (Fünf), mittlerer Punkt orange** |

## Icon-Idee
- **Würfel** = Zufall. Er ist um 14° nach links gekippt (wie die Glocke bei Läutwerk um 12°), weiß mit dunklen Augen, Eckradius 40 auf 168 px Kantenlänge.
- **Fünf Augen** = eine Liste mit Einträgen. Das **orange Auge in der Mitte** ist der gezogene Eintrag.
- **Drei orange Sektoren** im blauen Rad sitzen bewusst ungleichmäßig (60°, 30°, 90° breit, ungleiche Abstände). Das ist die Zufallsverteilung im Familiensystem: Zeitwerk und Heizwerk haben zwei Sektoren, Randowerk drei. Die Sektorgrenzen liegen wie bei den anderen auf Zahnlücken (Vielfache von 30°). In SVG-Winkeln (0° = Osten, im Uhrzeigersinn): −150°…−90°, −30°…0°, 60°…150°.
- Blaues Rad wie Zeitwerk, damit die Familie ausgewogen bleibt (zwei blaue, zwei orange Räder). Im Kleinen unterscheiden Würfel und drei Sektoren Randowerk klar von Zeitwerk.

## Dateien
Struktur wie bei Heizwerk, zum Kopieren ins spätere Randowerk-Repo:

| Ordner / Datei | Ziel im Repo | Inhalt |
|---|---|---|
| `brand/randowerk-icon.svg` | `docs/brand/` | App-Icon mit dunkler Kachel (rx 112) |
| `brand/randowerk-icon-transparent.svg` | `docs/brand/` | Zahnrad mit Scheibe, transparent |
| `brand/randowerk-logo-light.svg` / `-dark.svg` | `docs/brand/` | Logo + Wortmarke, dunkler bzw. heller Text (Schrift als Pfade) |
| `brand/readme-logo-light.png` / `-dark.png` | `docs/brand/` | README-Logo (**1600 × 512**, transparent) |
| `brand/social-preview.png` | `docs/brand/` | GitHub-Vorschaubild (1280 × 640) |
| `custom_components-brand/` | `custom_components/randowerk/brand/` | `icon`, `logo`, `dark_logo` jeweils auch `@2x` (Icon 256/512 px, Logo **400 × 128 / 800 × 256**, transparent) |
| `familie.png` | – | Alle vier Werke nebeneinander (2400 × 800), liegt neu hier; `heizwerk/branding/familie.png` bleibt unverändert |
| `vorschau.html` | – | Übersicht neben Zeitwerk, Läutwerk und Heizwerk |

**Abweichung von den Schwesterprojekten:** „Randowerk“ hat neun Buchstaben, bei gleicher Schriftgröße (190 px) ist die Wortmarke 1512 px breit statt rund 1340 px. Die Logo-Fläche ist deshalb **1600 × 512** statt 1440 × 512. Die HA-Brand-Logos behalten die kürzere Seite von 128 px (bzw. 256 px @2x), daher 400 × 128.

## Farben
| Rolle | Wert |
|---|---|
| Zahnrad | `#6fa8ff` |
| Sektoren, gezogenes Auge | `#ff8b4a` |
| Scheibe, Kachel, Augen, Text hell | `#141417` |
| Würfel, Text auf dunkel | `#f5f5f7` |
| Tagline | `#a9acb5` |

Identisch mit den Familienfarben; es kommt keine neue Farbe hinzu.

## Schrift und Tagline
**Inter Bold**, Wortmarke ohne Farbwechsel. Tagline im Social-Preview in Inter Regular, 34 px.
Vorschlag (Englisch wie bei den Schwesterprojekten): *Random values from lists for Home Assistant.* Deutsch: *Zufallswerte aus Listen für Home Assistant.* Bitte prüfen, ob der Funktionsumfang so stimmt (z. B. ob „Übergabe an andere Integrationen“ in die Tagline soll).

## Anwendung
- Auf hellem Grund `logo-light`, auf dunklem `logo-dark`; die Scheibe bleibt immer dunkel.
- Mindestens 24 px Zahnrad-Durchmesser; darunter verschwinden Zähne und Würfelaugen.
- Nicht umfärben, nicht strecken, Sektoren nicht verschieben, Würfelkippung beibehalten.

## Tonalität
Wie bei den Schwesterprojekten: sachlich, ruhig, technisch genau, Du-Form, kurze Sätze, keine Marketingsprache. Kein Glücksspiel-Vokabular („Jackpot“, „Glück“), sondern „ziehen“, „Liste“, „Eintrag“, „Wert“.
Beispiele: „Liste „Ansagen“: Eintrag 7 von 12 gezogen.“ · „Letzter Wert wird nicht wiederholt.“

## Quellen und Vorbehalt
- Heizwerk-Werte stammen aus `heizwerk/branding/` (BRANDING.md, SVGs); das Zahnrad ist dessen Pfad.
- Im Projektordner liegt kein Zeitwerk- oder Läutwerk-Branding. Für `familie.png` und `vorschau.html` wurden deren öffentliche Icon-/Logo-SVGs (`docs/brand/` in StiviDrum/zeitwerk und StiviDrum/laeutwerk) nur gelesen, nichts dorthin geschrieben (Regel 1.7). Die Familienregeln oben sind aus Heizwerk/BRANDING.md und diesen Dateien abgeleitet.
