# Lötwerk

**Dein Einstieg in die Elektronik** – ein Live-Kurs zum Löten für absolute Anfänger.

Lötwerk ist ein handwerklicher Beginner-Kurs: In zwei Stunden in der eigenen Werkstatt lernst du praktisch, mit echten Händen und ohne jede Vorkenntnis, was gutes Löten ausmacht. Am Ende nimmst du dein eigenes, funktionierendes LED-Projekt mit nach Hause.

## Inhaltsübersicht

| Datei | Beschreibung |
|---|---|
| `index.html` | Die Lötwerk-Website (Single-Page) |
| `css/style.css` | Stylesheet gemäß dem Design-Styleguide |
| `docs/styleguide.md` | Design-Styleguide (Markdown-Quelle) |
| `docs/styleguide.html` | Design-Styleguide (gerenderte HTML-Version) |
| `generate_hero.py` | Skript zum Erzeugen des Hero-Bildes (OpenRouter / FLUX) |
| `opencode.json` · `.agents/skills/` | Konfigurierte Agent-Skills |
| `skills-lock.json` | Versions-Pin der installierten Skills |

## Funktionen der Website

- **Responsive Single-Page-Landingpage** für den Lötkurs
- **Sektionen:** Hero, Warum Lötwerk, Lerninhalte, Einsatzgebiete, LED-Projekt, Werkstatt, Kursleiter, Ablauf, Preis, FAQ und Buchung
- **Design-System** auf Basis eines internen Styleguides (dunkle Werkstatt-Ästhetik mit warmen Kupfer-Akzenten)
- **Kontakt über `mailto:`-Link** zur Kursreservierung (noch keine automatisierte Buchung)

## Lokal starten

Eine HTTP-Verbindung ist nötig, damit die Seite und die Styles korrekt laden:

```powershell
python -m http.server 8000
```

Danach im Browser öffnen: <http://localhost:8000/index.html>

## Hero-Bild generieren (optional)

Das Hero-Bild kann wahlweise über eine Image-API erzeugt werden:

```powershell
$env:OPENROUTER_API_KEY="dein-key"
python generate_hero.py
```

Das Bild wird nach `images/hero.png` (bzw. `.jpg`) gespeichert. Ohne gesetzten `OPENROUTER_API_KEY` bricht das Skript mit einer klaren Fehlermeldung ab.

## Projekt-Struktur

```
.
├── index.html              # Website
├── css/
│   └── style.css           # Styles nach Styleguide
├── docs/
│   ├── styleguide.md       # Design-Styleguide (Quelle)
│   ├── styleguide.html     # Design-Styleguide (HTML)
│   └── styleguide.css
├── generate_hero.py        # Hero-Generierung
├── .agents/skills/         # Agent-Skills
├── opencode.json
└── skills-lock.json
```

## Technologien

- **HTML5** mit semantischen Elementen und ARIA-Labels
- **CSS** mit einem zentralen Design-System (CSS-Variablen, BEM-ähnliche Klassen)
- **Python 3** (Standardbibliothek, nur für die Bildgenerierung)

## Lizenz

Hinweis: Bitte Lizenzinformationen bei Bedarf ergänzen.