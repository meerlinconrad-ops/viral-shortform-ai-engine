# Deep Research & Masterplan: Der perfekte Viral-Feedback-Loop für Conrad KI

> [!IMPORTANT]
> **Kernaussage der Recherche:** Viralität auf TikTok, Instagram Reels und YouTube Shorts ist 2026 kein Glücksspiel, sondern ein **zweistufiger Regelkreis**:
> 1. **Pre-Publish-Qualitäts-Gate** (kein Video geht raus, das den Themen-Filter, das Hook-Gate und einen unabhängigen Skript-Prüfer mit Ø ≥ 9/10 nicht besteht).
> 2. **Post-Publish-Daten-Loop (48h-Zyklus)** über **Instagram Trial Reels** (risikofreies A/B-Testing von 3 Hooks) + automatisierte 48h-Auswertung per `n8n` & lokalem LLM direkt zurück in `learnings.md`.

---

## 1. Algorithmus-Realität 2026 (Fakten aus der Recherche)

Die drei Plattformen gewichten nicht Likes oder Follower, sondern **Vorhersage von Zuschauer-Zufriedenheit und Weiterverbreitung**:

| Plattform | Ranking-Signale (nach Gewicht) | Kritische Mechanik 2026 |
| :--- | :--- | :--- |
| **Instagram Reels** | 1. **Sends per Reach (DM-Shares)**<br>2. **Watch Completion Rate**<br>3. **Saves & Likes per Reach** | **Trial Reels:** Testet Videos isoliert an Nicht-Followern, ohne das Profil vollzuspammen. Wasserzeichen (z. B. TikTok-Logo) drosseln Reichweite sofort. |
| **TikTok** | 1. **Average Watch Time (% geschaut)**<br>2. **Replay / Loop Rate**<br>3. **Share- & Kommentar-Geschwindigkeit** | Startet in kleinen Kohorten; semantische Suche über gesprochene Transkripte + Untertitel + deutsche Hashtags. Creator Rewards erst ab 60 s. |
| **YouTube Shorts** | 1. **Viewed vs. Swiped Away (0–2 s)**<br>2. **Average View Duration (%)**<br>3. **Rewatches & Zufriedenheit** | Harte 2-Sekunden-Schranke: Hohe Swipe-Away-Rate kappt Distribution sofort. Komplett getrennt von Longform. |

### Ziel-Benchmarks für Viralität (Retention-Trichter)
- **0–3 s (Swipe-Zone):** **≥ 80 %** bleiben dran *(Gatekeeper — hier scheitern 80 % aller Videos)*
- **3–10 s (Commitment-Zone):** **≥ 60 %** noch dabei *(hier entscheidet die Brücke nach dem Hook)*
- **30 s+ (Watch-Through-Zone):** **≥ 50 %** *(bei 45–60 s Videos)* bzw. **70–85 %** bei kurzen 20–30 s Clips
- **Teilen-Rate (Sends per Reach):** Der eigentliche Multiplikator — Hits haben in der Praxis eine **mehrfach höhere Teilen-Rate** als Flops bei ähnlichen Likes.

---

## 2. DACH-KI-Marktanalyse 2026: Was jetzt wirklich zieht

Reine „Hier ist ChatGPT“-Videos sind tot. Was im deutschsprachigen Raum (u. a. bei Top-Creatorn wie *Herr Tech* und internationalen Visual-Explainern) durch die Decke geht:
1. **Konkrete Workflows & „Ich habe X durch KI ersetzt“:** Statt Theorie ein sichtbares Vorher/Nachher (z. B. *„Lokale KI übernimmt Angebots-Mails in 12 Sekunden“*).
2. **DSGVO, lokale KI & Anti-Abo-Falle:** Ein riesiger DACH-Trigger — europäische/lokale Alternativen auf eigener Hardware treffen genau den Nerv von Berufstätigen und Selbstständigen.
3. **Versteckte Risiken, Scams & Kosten-Wahrheiten:** Hoher Weiterleit-Reflex (*„Das muss mein Kollege / Chef sehen“*).
4. **Visueller Kontrast im Feed:** Während 95 % der KI-Kanäle in Schwarz + Neon-Blau untergehen, erzeugt das **Conrad KI Editorial CI** (Warmes Papier `#fbfaf8`, Deep Forest `#16291a`, Terracotta `#c8531a`, minimaler Text, echte Motion Graphics) sofort einen visuellen Stopp-Effekt.

---

## 3. Der geschlossene Viral-Feedback-Loop für Conrad KI

```mermaid
flowchart TD
    A["1. Themen-Filter\n(3x Ja: Neu · Folge · Weiterleit-Satz)"] --> B["2. 3-Zeilen-Briefing\n(Freigabe Merlin)"]
    B --> C["3. 3 Hook-Varianten\n(Konträr · Neugier · Zahl)"]
    C --> D["4. Skript + 5-Fragen-Test\n(Null KI-Sprech)"]
    D --> E["5. Unabhängiger Prüfer-Agent\n(Ø >= 9,0 · kein Wert < 8,5)"]
    E -->|"< 9,0"| D
    E -->|">= 9,0"| F["6. Lokale Produktion (0 €)\nOmniVoice + Remotion V2"]
    F --> G["7. A/B-Test via IG Trial Reels\n(3 Hooks · identischer Body)"]
    G --> H["8. Gewinner-Hook skalieren\nIG Feed · TikTok · YT Shorts"]
    H --> I["9. 48h-Autopsie (n8n + APIs)\nRetention 3/10/30s · Shares · Saves"]
    I --> J["10. Lokaler Analyst-Agent\nSchreibt 1 neue Regel in learnings.md"]
    J --> A
```

### Der „Trial-Reels-Cheat-Code“ (3x schnellere Lernkurve)
Anstatt 1 Video pro Thema blind zu posten und zu hoffen:
- Du renderst für jedes starke Skript **3 Hook-Varianten** (nur die ersten 3–4 Sekunden ändern sich — in Remotion + OmniVoice dauert das **< 45 Sekunden extra**!).
  - **Hook A (Wiedererkennen / Alltag):** *„Warum du bei ChatGPT jeden Tag zwei Stunden verbrennst.“*
  - **Hook B (Konträr / Provokation):** *„Lösch dein ChatGPT-Abo. Ernsthaft.“*
  - **Hook C (Harte Zahl / Folge):** *„Ein kleines Team verliert 14.200 € im Jahr durch genau diesen Klick.“*
- Alle 3 gehen als **Instagram Trial Reels** an isolierte Nicht-Follower-Kohorten.
- Nach **24 Stunden** gewinnt der Hook mit höchster **3s-Hold-Rate + Sends/Reach**. **Nur der Sieger** geht auf dein Hauptprofil, TikTok und YouTube Shorts.

---

## 4. Die 48h-Diagnostik-Matrix (Was die Zahlen dir genau sagen)

Nach 48 Stunden wird jedes Video exakt einer Diagnose zugeordnet — kein Bauchgefühl:

| Messwert nach 48 h | Diagnose | Sofortige Korrektur fürs nächste Video |
| :--- | :--- | :--- |
| **3s-Hold < 75 %** (oder YT Swiped Away > 30 %) | **Hook / Frame 0 zu schwach** | Stärkerer visueller Pattern-Interrupt ab 0,1 s; Hook härter auf Wiedererkennen + Folge zuspitzen |
| **3s OK, aber 10s < 55 %** | **Brücke nach Hook leer / zu langsam** | Kein Anlauf! Sofort die konkrete Konsequenz oder das erste Beispiel ab Sekunde 4 liefern |
| **10s OK, aber 30s < 45 %** | **Mitte hängt durch** | Re-Hook bei Sekunde 15–25 einbauen (Wendung, zweites Beispiel, visueller Farbwechsel Hell/Dunkel) |
| **Retention stark, aber Views flach** | **Teilen-Rate (Shares) zu niedrig** | Konkretes Personen-Bild einbauen (*„Schick das dem einen Kollegen, der noch alles abtippt“*) |
| **Views hoch, aber wenig Follower** | **Kein klares Kanal-Versprechen am Ende** | 1 konkreter Satz am Schluss, was man hier regelmäßig bekommt + genau 1 Frage |

---

## 5. Technische Umsetzung auf deinem bestehenden Stack (0 € Zusatzkosten)

Du hast bereits alle Bausteine lokal auf deinem MacBook M1 Max + Hetzner-Server:

1. **Produktion (`~/SocialMedia/FacelessStudio`):**
   - `social-media-basics.md` + `kanal-profil.md` + `learnings.md` als lebendes Gedächtnis.
   - `scripts/build_episode.sh` erzeugt per JSON-Skript in < 90 Sekunden Merlins Stimme (OmniVoice) + 2.5D Motion Graphics (Remotion).
   - **Neu zu ergänzen:** `--hooks 3`-Flag im Build-Skript, das automatisch 3 Hook-Varianten aus einem Skript rendert.
2. **Unabhängiger Prüfer (Subagent):**
   - Frischer Agent ohne Vorgeschichte prüft jedes Skript strikt nach `social-media-basics.md` (Hook, Retention, menschliche Sprache, Logik, Fakten). Unter Ø 9,0 wird automatisch nachgebessert, bevor überhaupt gerendert wird.
3. **Automatisierter 48h-Analytics-Loop (`n8n` + lokales Ollama):**
   - **YouTube Data API v3** + **Instagram Graph API** (via `n8n` Schedule-Trigger 48 h nach Upload) speichern Views, Reach, Shares, Saves und Retention in `FacelessStudio/data/metrics_log.json`.
   - TikTok-Zahlen (3s/10s/30s-Kurve) werden 1× alle 2 Tage in 30 Sekunden ergänzt (da TikTok-Retention-Kurven API-seitig eingeschränkt sind).
   - Lokales LLM (Ollama / Gemma 4) vergleicht Top-20-% vs. Flops und hängt automatisch **1 konkrete Regel** an `learnings.md` an.
4. **Freigabe-Regel (unverhandelbar):**
   - **Kein automatisches Posten** — jedes fertige Video landet mit fertiger Beschreibung, 5 deutschen Hashtags und angepinntem Kommentar-Entwurf zur Freigabe („ok, raus“).

---

## 6. 30-Tage-Sprint bis zum ersten viralen Durchbruch

| Phase | Ziel | Konkrete Aktionen |
| :--- | :--- | :--- |
| **Woche 1 — Fundament & Kalibrierung** | `kanal-profil.md` finalisieren, 5–10 Vorbilder auswerten, erste 5 Videos testen | Interview abschließen → 5–10s Visual-Probe abnehmen → 5 Videos (mit je 3 Trial-Reel-Hooks) starten → 10–15 Min./Tag Konto in der KI-Nische aufwärmen |
| **Woche 2 — Hook- & Retention-Optimierung** | 3s-Hold konstant ≥ 80 % und 10s ≥ 60 % knacken | 48h-Autopsie nach jedem Video → Verlierer-Muster streichen, Top-2-Hook-Formate doppelt bespielen → 1 Video/Tag auf allen 3 Plattformen |
| **Woche 3 — Share- & Serien-Hebel** | Ersten Ausreißer (> 50k–100k Views) auslösen | Die 2 besten Themen aus Woche 1–2 als **wiedererkennbare Serie** (Teil 1, 2, 3) ausbauen; gezielte Weiterleit-Momente testen |
| **Woche 4 — Skalierung & Monetarisierung** | Gewinner-Formel auf 1–2 Videos/Tag hochfahren & Leads/Affiliates aktivieren | `n8n`-Analytics-Loop voll aktiv; Bio-Link + Kommentar-Keyword (`SYSTEM`) auf `conrad-ki.com` + erste KI-Tool-Affiliates; beste Shorts als YouTube-Longform-Skript vormerken |
