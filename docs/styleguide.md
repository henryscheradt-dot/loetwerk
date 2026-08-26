# Lötwerk – Design-Styleguide

> **Intern · Design-System** — Grundlage: hochwertige Elektronik-Werkstatt · 80 % Werkstatt, 20 % Maker

---

## 1 · Grundlagen

Lötwerk ist ein Handwerksunternehmen mit Fokus auf Einsteigerkurse zum Löten und zur Elektronik.

| Bereich | Beschreibung |
|---|---|
| **Zielgruppe** | Primär Jugendliche bis Mitte 20, grundsätzlich keine Altersgrenze. Anfänger müssen sich willkommen und nicht überfordert fühlen. |
| **Markenwerte** | Werkstatt · Professionell · Gemeinschaftlich |
| **Designgewichtung** | 80 % klassische Handwerkswerkstatt, 20 % moderne Elektronik-/Maker-Ästhetik |

Die Website soll vermitteln: echtes Handwerk, professionelles Arbeiten, gemeinsames Lernen, Elektronik und Technik, „Ich kann das selbst bauen" und eine offene, unkomplizierte Atmosphäre. Sie soll sich wie eine echte, hochwertige Werkstatt anfühlen – **nicht** wie eine Schule, ein klassischer Bildungsträger oder ein modernes Tech-Startup.

---

## 2 · Grundstimmung

| Ja | Nein |
|---|---|
| dunkel & hochwertig | futuristisch / neonlastig |
| handwerklich & präzise | verspielt / kindlich / Gaming |
| professionell | Cyberpunk-Stil |
| warm & zugänglich | chaotische, schmutzige Werkstattoptik |
| authentisch | grungige Gestaltung |

---

## 3 · Farbwelt

Dunkle, industrielle Grundlage mit warmen Werkstattfarben. **Dunkel dominiert, warme Töne werden gezielt als Akzent gesetzt.** Keine großflächigen grellen oder neonartigen Farben.

### Basis — dunkle Metalltöne

| Name | Hex | CSS-Variable | Verwendung |
|---|---|---|---|
| Tiefschwarz | `#0D0D0D` | `--ink` | Footer, tiefste Flächen |
| Anthrazit | `#141414` | `--bg` | Seitenhintergrund |
| Steingrau | `#1E1E1E` | `--bg-alt` | Abschnitts-/Kartenflächen |
| Stahlgrau | `#2A2A2A` | `--steel` | Border, Hover-Flächen |

### Akzente — warme Kupfer-/Messing-/Rosttöne

| Name | Hex | CSS-Variable | Verwendung |
|---|---|---|---|
| Kupfer (Primärakzent) | `#B05C2A` | `--accent` | Buttons, Links, Headlines |
| Messing (hell) | `#D97B3F` | `--accent-hi` | Hover, Aufhellung |
| Rostbraun (gedämpft) | `#8A4621` | `--accent-lo` | untergeordnete Akzente |

> **Finale Akzentfarbe offen.** Der Kupferwert `#B05C2A` ist die aktuelle Basis und im weiteren Prozess zu bestätigen. Grundregel: *Dunkle Farben dominieren, warme Farben gezielt gesetzt.*

```css
:root {
  --bg:        #141414;
  --bg-alt:    #1E1E1E;
  --steel:     #2A2A2A;
  --ink:       #0D0D0D;
  --accent:    #B05C2A;   /* final zu bestätigen */
  --accent-hi: #D97B3F;
  --accent-lo: #8A4621;
  --text:      #F2F2F2;
  --text-dim:  #B9B9B9;
}
```

---

## 4 · Typografie

Handwerklich und charaktervoll, aber immer lesbar. Kräftige Headlines, ruhiger Fließtext.

| Einsatz | Empfehlung | Eigenschaften |
|---|---|---|
| **Überschriften** | z. B. `Oswald` (600–700) | kräftig, markant, etwas rau/handwerklich, selbstbewusst |
| **Fließtext** | z. B. `Inter` oder `Segoe UI` | ruhig, sehr gut lesbar, professionell, digital |

**Vermeiden:** Sci-Fi-/Gaming-Schriften, übermäßig dekorative Schriften, Comic-Schriften.

### Größenskala

| Ebene | Größe | Beispiel |
|---|---|---|
| H1 | `3rem` | Überschrift |
| H2 | `2rem` | Abschnittstitel |
| H3 | `1.2rem` | Untertitel |
| Body | `1rem` | Fließtext |

---

## 5 · Logo

Kräftig, robust, handwerklich, prägnant, gut lesbar, zeitlos — wie ein Werkstattschild. Der Name „Lötwerk" soll eine starke visuelle Präsenz haben.

- **Richtung:** kräftig & robust, handwerklich, zeitlos, prägnant, starke Präsenz des Namens
- **Nicht:** futuristisch / Gaming, übermäßig komplexes Elektronik-Symbol, verspieltes Jugendlogo

---

## 6 · Buttons & UI

Robust, funktional, hochwertig. Klare rechteckige Formen, dezente Borders, warme Akzente für wichtige Aktionen.

```css
.btn { border-radius: 4px; font-weight: 600; }
.btn--primary { background: var(--accent); }
.btn--outline { border: 2px solid var(--accent); }
```

**Vermeiden:** übermäßig pillenförmige Elemente, Glassmorphism, Neon-Glow, futuristische HUD-Elemente.

---

## 7 · Formensprache

Robust statt verspielt. Klare Kanten, leichte Rundungen, stabile geometrische Formen, technische Linien, rechteckige Karten, dezente Rahmen. **Border-Radius sparsam verwenden.**

| Element | Border-Radius |
|---|---|
| Technische Elemente / Tags | `4px` |
| Buttons | `8px` |
| Karten | `10px` |

```css
.card { border-radius: 10px; }
.btn  { border-radius: 8px; }
.tag  { border-radius: 4px; }
```

---

## 8 · Oberflächen & Texturen

„Werkstatt" bedeutet nicht „dreckig". Saubere, hochwertige, dunkle metallische Flächen.

- **Erlaubt:** dezente Metall-, Platinen-, Leiterbahn-Muster, feine technische Muster
- **Nicht:** starke Grunge-Textures, übermäßiger Rost, künstliche Kratzer, chaotische Industrial-Optik

```css
/* dezente Platine-Struktur als Hintergrund */
background:
  repeating-linear-gradient(45deg,
    rgba(255,255,255,0.02) 0 2px,
    transparent 2px 10px);
background-color: var(--bg);
```

---

## 9 · Grafische Elemente

Leiterbahnen, technische Linien, Platinenstrukturen, kleine Markierungen, Werkstatt-/Industrie-Symbole, dezente technische Beschriftungen, Linien und Raster. **Subtil — unterstützend, nie ablenkend.**

---

## 10 · Bildsprache

Dokumentarisch, hochwertig, nah am Handwerk. Prozess statt Pose.

- **Fokus:** Hände beim Löten, Lötkolben, Platinen, Lötstellen, Kabel, Bauteile, Werkzeuge, Messgeräte, Werkbank, Material, Detailaufnahmen.
- **Vermeiden:** gestellte Stockfotos, übertrieben lachende Business-Teams, generische Technologie-Bilder, futuristische 3D-Elektronik, sterile Laboroptik.

---

## 11 · Layout

Professionell und strukturiert. Klare Hierarchie, großzügige Abstände, starke Headlines, kurze verständliche Textblöcke, klare Call-to-Actions, gute visuelle Führung. **Nicht überladen.** Große, starke Bilder können mit technischen Details und Typografie kombiniert werden.

---

## 12 · UX & Zielgruppenansprache

Ein Anfänger muss sich sofort zurechtfinden. Ton: **„Du kannst das lernen."** — den Besucher ernst nehmen, ohne unnötige Einstiegshürden. Die Website muss schnell beantworten:

1. Was ist Lötwerk?
2. Was lerne ich?
3. Für wen ist der Kurs?
4. Muss ich Vorkenntnisse haben?
5. Was brauche ich?
6. Was kann ich am Ende selbst?
7. Wann finden Kurse statt?
8. Wie kann ich teilnehmen?

---

## 13 · Design-Regel

> „Passt das zu einer hochwertigen, professionellen Elektronik-Werkstatt, in der Menschen gemeinsam lernen, selbst zu löten?"

Wenn ein Element zu stark nach **SaaS, Gaming, Cyberpunk, Schule, Kinderwebsite oder generischem Start-up** aussieht, wird es verworfen oder angepasst. Die Website soll sich wie eine **digitale Verlängerung der Lötwerkstatt** anfühlen.

---

*Lötwerk — Design-Styleguide · v1 · Werkstatt & Elektronik*