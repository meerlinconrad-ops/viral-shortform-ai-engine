# Conrad KI — Motion-Graphics Style Guide (Style A2: Dark-Glow Spotlight)

> **Basis:** Variante **A2** (`Dark-Glow Spotlight & Data Leak`) im offiziellen **Conrad KI Corporate Identity**.
> **Regel #1:** **Keine statischen Bilder mit Ken-Burns-Zoom!** Jede Szene ist echtes, mehrschichtiges **Motion Graphics** (wie *Kopfschalter Phase 2 × Fireship × Simplicissimus*) — jede 1,5–2,5 Sekunden ein sichtbarer visueller Beat (Objekt-Pop, UI-Animation, Daten-Counter, Kamera-Push oder harter Schnitt).

---

## 1. Farbpalette (Conrad KI Dark-Glow System)

| Rolle | Name | Hex | Einsatz |
| :--- | :--- | :--- | :--- |
| **Canvas (Basis)** | Obsidian Forest Void | `#09110b` | Hintergrund (90 % der Fläche, max. Scroll-Stopp-Kontrast) |
| **Spotlight-Glow** | Deep Forest Glow | `#16291a` → `#1e3822` | Radialer Boden-/Center-Spotlight-Kegel hinter dem Hauptobjekt |
| **Akzent (Signal)** | Burnt Terracotta | `#c8531a` | Aktive Highlight-Wörter, Gefahren-Indikatoren, aktive Schalter, Progress-Bar |
| **Akzent-Glow** | Warm Amber Rim | `#f59e0b` | Feines Rim-Light / Halo um Fokus-Objekte & wichtige Zahlen |
| **Primär-Text** | Warm Paper | `#fbfaf8` | Headlines, aktive Untertitel, Vektor-Linien |
| **Sekundär-Text** | Muted Sage | `#9caea0` | Sub-Labels, Terminal-/Code-Metadata, inaktive UI-Elemente |
| **Status OK** | Emerald Signal | `#22c55e` | Nur für „Gelöst / Sicher / DSGVO-OK“-Umschaltmoment |

**Verboten:** Bunte Regenbogen-Wechsel, weißer Kasten ums Logo, grelles Neon-Pink/Cyan (bricht Conrad KI CI).

---

## 2. Typografie & Hierarchie (1080 × 1920)

| Ebene | Schrift | Größe | Stil & Einsatz |
| :--- | :--- | :--- | :--- |
| **Hook-Headline (0–2,5 s)** | `Fraunces` (Bold 800) | `84–96 px` | Max. 2–4 Wörter, zentriert im oberen Mitteldrittel (`y: 300–480 px`), 1 Signalwort in `#c8531a` |
| **Daten / Zahlen / Counter** | `JetBrains Mono` / Mono (800) | `92–120 px` | Animierte Zahlen-Counter (`0 → 100%`, `1.250 €`, `3 Sek.`) mit leichtem Terracotta-Glow |
| **Kinetic Captions** | `DM Sans` (ExtraBold 800) | `62–68 px` | **2–3 Wörter pro Block**, Pop-in per Spring (`damping: 14, stiffness: 260`), aktives Wort in `#c8531a` oder `#f59e0b`, **immer bei `bottom: 680 px`** (über der TikTok/IG Safe Zone!) |
| **UI-/Diagramm-Labels** | `DM Sans` (Medium 600) | `34–40 px` | Innerhalb animierter UI-Karten (ChatGPT-Settings, Server-Nodes, Pfeile) |
| **Markenzeichen** | Conrad KI Logo (`logo.png`) | `height: 44 px` | `filter: invert(1)` + `mixBlendMode: "screen"`, dezent oben mittig (`top: 190 px`, `opacity: 0.72`) |

---

## 3. Safe Zones (1080 × 1920 — Pflicht)

- **Oben frei:** `0–250 px` (nur dezente Progress-Bar + Branding)
- **Rechts frei:** `930–1080 px` (Like/Comment/Share-Icons)
- **Unten frei:** `1260–1920 px` (660 px Puffer für Caption/Audio-Bar — **Untertitel liegen darüber bei `y ≈ 1150–1240 px`**)
- **Bühne (Hero Motion Zone):** `x: 90–930 px`, `y: 320–1120 px` — hier passiert 100 % der Motion Graphics.

---

## 4. 5-Layer Motion-Graphics-Architektur (Remotion V5)

Jeder Beat (1,5–3,0 s) besteht aus **5 unabhängigen animierten Layern** statt einem flachen Bild:

1. **Layer 0 — Lebender Void-Hintergrund (Permanent):**
   - `#09110b` + langsam atmender radialer `#16291a`-Spotlight + feines bewegtes Dot-Grid (`opacity: 0.14`) + 18 langsame Bokeh-/Licht-Partikel (Drift).
2. **Layer 1 — Dynamische Kamera & Übergänge:**
   - **Harte Schnitte** zwischen Beats (keine langsamen Crossfades!).
   - Beat-Entry mit **Whip-Scale / Spring-Snap** (`scale 0.88 → 1.0` in `6 Frames`, `0,2 s`) oder **3D-Perspective-Tilt** (`rotateX/rotateY`).
3. **Layer 2 — Nano Banana Hero-Objekt (Isolierter Cutout / Dark-Void Asset):**
   - Keine Vollbild-Szenen! Nano Banana generiert **einzelne, zentrierte 3D-/Editorial-Objekte auf reinem `#09110b` Void** (z. B. glühender Schalter, Tresor, Datenstrom-Kopf, Server-Würfel, Schachfigur), eingeblendet mit `mixBlendMode: "screen"` / sauberem Mask-Cutout.
   - Objekt **schwebt / atmet / rotiert leicht** (Sinus-Float + Beat-Pulse auf Audio-Akzenten).
4. **Layer 3 — Live-Animierte Vektor- & UI-Motion (Remotion SVG / React):**
   - Das macht den Unterschied zwischen „Slideshow“ und **echtem Motion Graphics**:
   - Animierte **UI-Elemente**, die sich *wirklich bewegen*: ein echter iOS/ChatGPT-Toggle-Switch der umklappt, ein Cursor der klickt, ein Datenstrahl (animierte SVG `strokeDashoffset`-Linien), ein hochzählender Euro-/Prozent-Counter, aufpoppende Warn-Badges, Split-Screen-Vergleiche.
5. **Layer 4 — Kinetic Typography & Audio-Sync:**
   - Wortgenaue Pop-in-Captions + synchronisierte **Micro-SFX** (`tick`, `pop`, `sub_hit` bei genau -18 dB unter Voice, **0,3 s Stille vor der Pointe**).

---

## 5. Nano Banana Prompt-Blueprint (für isolierte Motion-Assets)

Jedes Asset für Layer 2 wird mit **Nano Banana** (`image-generator` / Gemini Image) nach exakt diesem Schema generiert, damit es sich nahtlos in Remotion animieren lässt:

```text
Minimalist high-contrast dark-glow editorial 3D icon/object for viral motion graphics:
[KONKRETES OBJEKT, z.B. "a sleek glowing mechanical toggle switch with a fiery burnt-terracotta (#c8531a) indicator light"].
Centered single isolated hero object with generous empty margin around it.
Pure pitch-dark obsidian forest background (#09110b), subtle deep forest green (#16291a) volumetric spotlight glow behind the object, crisp burnt terracotta (#c8531a) and warm amber (#f59e0b) rim lighting.
Ultra-clean Apple-keynote meets Kopfschalter dark-glow aesthetic.
NO text, NO letters, NO numbers, NO watermarks, NO cluttered background, NO borders.
Square 1:1 composition, razor-sharp edges.
```

---

## 6. Pacing- & Viral-Regeln (Verbindlich vor jedem Render)

| Regel | Zielwert |
| :--- | :--- |
| **Frame 0 (Sekunde 0,0)** | Muss als Standbild + Cover funktionieren: großes Hero-Objekt + max. 3–4 Wörter Hook-Headline + Bewegung ab Frame 1 (`0,03 s`) |
| **Visueller Beat-Wechsel** | Alle **1,5 – 2,5 Sekunden** neuer visueller Impuls (Objekt-Wechsel, UI-Aktion, Zahl, Kamera-Sprung) |
| **Re-Hook** | Bei Sekunde **4–6**, **15–20** und **30–35** klarer Musterbruch (z. B. Farbwechsel auf Terracotta-Alert oder echter UI-Demo-Klick) |
| **Loop-Ende** | Schluss-Frame greift das Hook-Objekt visuell wieder auf → nahtloser Re-Watch-Loop |
| **Länge** | **35–48 s** (max. Retention) oder **61–65 s** (TikTok Creator Rewards ab 10k Followern) |
| **10-Sekunden-Probe** | Vor jedem neuen Serien-Format erst **10 s Proof-of-Concept** rendern & abnehmen! |


---

## 7. Anti-AI-Slop & Originalitäts-Regel (Pflicht)
- **Keine Wiederverwendung von Bildern oder Szenen** aus älteren Videos — jedes Video bekommt eigene, frisch generierte Nano-Banana-Assets und maßgeschneiderte Motion-Graphics-Komponenten passend zum Thema.
- Einheitlich bleiben nur die **Conrad-KI-Marken-Elemente** (Farb-Tokens `#0a120c / #16291a / #c8531a / #fbfaf8`, `DM Sans`, transparentes Logo `logo_dark_transparent.png`, Stimme).
