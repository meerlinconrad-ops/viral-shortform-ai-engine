# Viral Short-Form AI Engine (24/7 Local Outlier Radar + 7-Agent Factory + Self-Improvement)

> **Komplettes Open-Knowledge-Repo** — erstellt von Merlin Conrad für Dennis (`@kopfschalter`) & Claude Code.  
> **Stand:** 17.12.2026 · **244 analysierte Viral-Outlier-Videos** · **19 tiefe Kanalprofile** · **40 kuratierte Referenz-Kanäle** · **0 € Cloud-Token-Kosten** (lokales Qwen 4 / Ollama).

## Was in diesem Repo steckt

| Ordner / Datei | Inhalt |
| :--- | :--- |
| **[`CLAUDE.md`](CLAUDE.md)** | Direktes Onboarding & System-Regeln für **Claude Code** (einfach Repo klonen & loslegen) |
| **[`scripts/viral_radar_engine.py`](scripts/viral_radar_engine.py)** | 24/7 Viral-Outlier-Radar über **40 Kanäle** (`reference_channels.txt`) + **18 Trend-Queries** → SQLite DB (`outlier_score >= 1.8×` Median) |
| **[`scripts/run_7agent_pipeline.py`](scripts/run_7agent_pipeline.py)** | **7-Agenten-Pipeline** im **25-Sekunden-Loop-Breakout-Format** inkl. Breite-Masse-Filter & gnadenlosem **Anti-Einheitsbrei-Kritiker-Gate (≥ 9,0/10)** |
| **[`scripts/auto_10k_engine.py`](scripts/auto_10k_engine.py)** | End-to-End Orchestrator: Self-Improvement → 7 Agenten → OmniVoice (`-14 LUFS`) → Remotion Render → Qwen-4 QA |
| **[`scripts/qa_video_critic.py`](scripts/qa_video_critic.py)** | Deterministische Audio-Tail-/LUFS-Prüfung + Qwen-4 Frame-für-Frame Contact-Sheet-QA |
| **[`scripts/self_improve_loop.py`](scripts/self_improve_loop.py)** | Auswertung von `metrics_log.csv` + `*.qa.md` + `learnings.md` → automatisches Briefing fürs nächste Video |
| **[`remotion/`](remotion/)** | Produktive Remotion 9:16 Templates (`ConradKiAutoV8.tsx`, `ConradKiV7KiRoi.tsx`, `ConradKiV6Bussgeld.tsx`) |
| **[`data/viral_intelligence.db`](data/viral_intelligence.db)** | Komplette SQLite-Datenbank (**244 Videos**) + [`viral_intelligence_export.json`](data/viral_intelligence_export.json) & [`.csv`](data/viral_intelligence_export.csv) |
| **[`data/account_profiles/`](data/account_profiles/)** | **19 tiefe Qwen-4-Kanalanalysen** (Kopfschalter, Herr Tech, Alex Hormozi, Fireship, Dan Koe, Niklas Volland u. v. m.) |
| **[`docs/`](docs/)** | Komplette Architektur, Retention-Diagnosen, Sekunde-für-Sekunde-Learnings, Style-Guide & Q1-Roadmap |

## Architektur (Überblick)

```text
[24/7 Viral-Outlier-Radar (40 Kanäle + 18 Trend-Queries)]
                    │ (Qwen 4 Vision lokal -> SQLite)
                    ▼
        [viral_intelligence.db]  ◄──  [Daily Analytics -> metrics_log.csv]
                    │                                │
                    ▼                                ▼
          [self_improve_loop.py] ──► [next_video_briefing.md]
                    │
                    ▼
  [7-Agenten-Pipeline (run_7agent_pipeline.py · 25s Breakout)]
   Agent 1 (Trend/Breite Masse) -> Agent 2 (0-1s Hook)
   -> Agent 3 (Script) <-> Agent 4 (Anti-Einheitsbrei-Kritiker >= 9.0)
   -> Agent 5 (Visuals) -> OmniVoice (-14 LUFS) -> Remotion Render
   -> Agent 6 (qa_video_critic.py Frame-QA) -> Buffer Peak-Scheduling
```

## Schnellstart für Claude Code
```bash
git clone https://github.com/meerlinconrad-ops/viral-shortform-ai-engine.git
cd viral-shortform-ai-engine
# In Claude Code öffnen -> CLAUDE.md wird automatisch geladen!
```
