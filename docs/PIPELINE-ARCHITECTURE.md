# Conrad KI — 7-Agenten Autonome Content-Factory (0 € Cloud-Tokens · Qwen 4 lokal)

> **Ziel-Takt (verbindlich seit 16.12.2026):**
> - **Mo–Fr:** **2 Videos/Tag** (Slot 1: `12:30` · Slot 2: `18:30` — 6 h Abstand)
> - **Sa & So:** **3 Videos/Tag** (Slot 1: `10:00` · Slot 2: `14:30` · Slot 3: `19:00` — 4,5 h Abstand)
> - **= 16 Videos/Woche**, jedes 100 % einzigartig (0 Recycling, 0 AI-Slop), alle als **Buffer-Draft** (kein Auto-Post ohne Merlins „ok, raus“).

---

## Die 7 spezialisierten Agenten & ihre Skills

| # | Agent | Zugewiesene Skills & Quellen | Exakter Output | Qualitäts-Gate |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Trend & Outlier Researcher** | `viral_intelligence.db` (24/7 Outlier-Radar) · `metrics_log.csv` · `social-media-basics.md` (Abschn. 3) | `01_topic_briefing.json` (3-Zeilen-Briefing, Fakten, KMU-Bezug, Zielgruppe) | **3×-Ja Themen-Filter** (Neu für 8/10 · Erwartungsbruch · Weiterleit-Satz) |
| **2** | **Hook-Architect (0–3 s)** | `copywriting` · `marketing-psychology` · Top-Outlier-Hooks aus `viral_intelligence.db` | `02_hooks.json` (5 Hook-Varianten nach 5 Mustern + Frame-0-Szene + Sieger-Empfehlung + 2 Trial-Reel-Hooks) | **Hook-Gate:** Wiedererkennen + Spannung + **echte filmische Szene** (kein UI-Toggle/„Stopp!“) |
| **3** | **Human Scriptwriter** | `avoid-ai-writing` · `social-media-basics.md` (Abschn. 5–7) · `learnings.md` | `03_script.json` (10 Beats, 110–125 Wörter ≈ 38–44 s, Beat ≤ 3 s, 2-Frame-Flash bei Beat 6, 1 Share-Moment, 1 Frage) | **5-Fragen-Test** auf jeden Satz (0 KI-Sprech, keine Doppelpunkt-Ansagen, keine Fakten-Übertreibung) |
| **4** | **Independent Script Critic** | Frischer Qwen-4-Call **ohne Vorgeschichte** + strenge Prüfliste | `04_script_review.json` (Noten 1–10 für Hook, Retention, Menschlichkeit, Logik, Fakten) | **Gate 1:** Schnitt **≥ 9,0** & keine Kategorie **< 8,5** → sonst automatischer Rework-Loop an Agent 3 (max. 2 Runden) |
| **5** | **Visual & Motion Director** | `STYLE-GUIDE.md` (A2 Dark-Glow) · `taste-skill` · `frontend-design` · `remotion-best-practices` | `05_storyboard.json` (10-Beat-Storyboard, 4 einzigartige Nano-Banana-Prompts, Kamera-Bewegungen, SFX-Timing, Safe Zones) | **Anti-AI-Slop-Check:** 0 recycelte Bilder, 0 Emojis, `DM Sans` einheitlich, Untertitel `bottom: 750 px` |
| **6** | **Audio, Render & Video QA Critic** | `OmniVoice` (`conrad_ki_creator_ref.wav` oder ElevenLabs) · `Remotion` · `qa_video_critic.py` | `final.mp4` (1080×1920, 30 fps, `-14 LUFS`) + `final.qa.md` | **Gate 2:** Audio-Ende ungeschnitten (`tail_ok: true`) + Qwen-4 Frame-für-Frame-Prüfung aller 10 Beats |
| **7** | **Distribution & Retention Optimizer** | `Buffer` (`@conradki2026` IG · `@conrad.ki` TikTok · `@conradki` YT) · `self_improve_loop.py` | `06_distribution.txt` (Plattform-Texte, Tags, Pinned Comment) + Upload CDN + `POSTEN-JETZT/` + Buffer-Draft | **Pflicht:** Offizielles KI-Label AN · 1 IG-Konto (kein Duplikat!) · nach 24/48 h Zahlen zurück an Agent 1 |

---

## Ausführungsbefehl (0 € lokal — auch für Hermes)
```bash
python3 ./scripts/run_7agent_pipeline.py
```
Erzeugt vollautomatisch ein komplettes, geprüftes Produktionspaket (Agent 1 → 5 + Posting-Copy) unter `episodes/ep_YYYYMMDD_HHMM/`.
