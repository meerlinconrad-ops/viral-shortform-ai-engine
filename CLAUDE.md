# CLAUDE.md — Autonomous Viral Short-Form AI Engine (Knowledge Transfer)

Willkommen! Dieses Repository enthält das **komplette, produktive Short-Form-AI-System** (0 € Cloud-Token-Kosten durch lokales Qwen 4 / Ollama + OmniVoice + Remotion + 24/7 Viral-Outlier-Radar + Self-Improvement-Loop), zusammengestellt von **Merlin Conrad** für **Dennis (@kopfschalter) & sein Claude Code**.

## Wie du (Claude Code) dieses Repo für Dennis nutzt
1. **Lies zuerst die Daten & Geheimnisse:**
   - `docs/LEARNINGS-AND-RETENTION-SECRETS.md` — echte Sekunde-für-Sekunde-Retention-Kurven, 200er-Pool-Breakout-Mathematik, Anti-Shadowban-Regeln & OmniVoice-Tuning.
   - `docs/PIPELINE-ARCHITECTURE.md` — die 7 spezialisierten Agenten inkl. **Breite-Masse-Filter** & **zynischem Anti-Einheitsbrei-Kritiker-Gate (≥ 9,0/10)**.
   - `data/viral_intelligence_export.json` & `data/viral_intelligence.db` — **144 live analysierte Viral-Outlier-Videos** (mit `outlier_score`, `hook_type`, `hook_visual`, `pacing_sec`, `colors`, `typo_style`, `share_trigger`, `spoken_hook_0_3s`, `save_trigger`, `comment_bait`, `mass_appeal_score`).
   - `data/account_profiles/` — **19 tiefe Qwen-4-Kanalanalysen** (u. a. `Kopfschalter.md`, `herr_tech.md`, `AlexHormozi.md`, `Fireship.md`, `DanKoeTalks.md`, `niklasvolland.md`).
2. **Wenn Dennis sein eigenes System nachbauen will:**
   - Passe `scripts/reference_channels.txt` (40 Kanäle) und `TREND_QUERIES` (18 Suchanfragen) in `scripts/viral_radar_engine.py` auf Dennis' Nische an.
   - Starte `python3 scripts/viral_radar_engine.py` als persistenten 24/7-Hintergrunddienst (`launchd` auf macOS / `systemd` auf Linux).
   - Nutze `scripts/run_7agent_pipeline.py` (Agent 1–5 + 7 mit 25-Sekunden-Loop-Breakout-Format, 65–78 Wörter, Punch in den ersten 4 Wörtern!) + `scripts/auto_10k_engine.py` + `scripts/qa_video_critic.py`.
   - Nutze `remotion/ConradKiAutoV8.tsx` (oder `ConradKiV7KiRoi.tsx` mit einzigartigen 9:16-Szenen) als Remotion-Vorlage.

## Wichtigste empirische Regeln (nicht verwässern!)
- **0:01 Drop-off killen:** Schock-Zahl, Konflikt oder Hack-Versprechen **in den allerersten 4 Wörtern (Sekunde 0,0–1,0)** — niemals 2 Sekunden Anlauf!
- **Breite Masse zuerst:** Themen müssen **8 von 10 normale Leute im Feed** jucken (Alltag, Geld, Zeit, versteckte Hacks, Psychologie) + echten **Speicher-Grund (Bookmark)** liefern — sonst wischen 97 % im 200er-Test-Pool weg.
- **Länge für Breakout:** **22–28 Sekunden (65–78 Wörter)** + harter Re-Hook in der Mitte + scharfe Frage / Loop-Ende → zielt auf **≥ 25 % Full-Watch**.
- **Anti-Einheitsbrei-Kritiker (Agent 4):** Bewertet ohne Vorgeschichte; alles unter `9,0/10` geht automatisch in den Rework-Loop.
- **Audio:** Kein `silenceremove` am Wortende (sonst werden letzte Silben abgeschnitten!), nur `0.01s / -42dB` am Anfang + `-14 LUFS` Loudnorm + Beat 1 mit `speed=1.06`.
- **Instagram Duplicate-Regel:** Niemals dasselbe Video auf 2 IG-Konten laden → immer nur 1 Upload + offiziellen Collaborator einladen.
- **DACH 2026 Peak-Posting-Zeiten:** Mo–Fr `11:30 / 11:45 / 12:00` & `17:15 / 17:30 / 18:00`; Sa–So `09:30–10:00`, `14:00–14:30`, `18:15–19:00` (niemals tote Nacht-Slots!).
