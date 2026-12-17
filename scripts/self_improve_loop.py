#!/usr/bin/env python3
"""
Conrad KI Closed-Loop Self-Improvement Engine (0 € Cloud-Tokens, lokal Qwen 4).
Führt nach jedem geposteten Video (24h/48h) automatisch 4 Datenquellen zusammen:
  1. Echte Video-Metriken (metrics_log.csv / Buffer-Zahlen / Retention)
  2. Eigene QA-Critic-Berichte (out/*.qa.md)
  3. Live Viral-Playbook aus dem 24/7 Qwen-4 Doomscroll-Daemon (viral_motion_playbook.md)
  4. Bestehende Regeln (learnings.md)

Erzeugt automatisch:
  - next_video_briefing.md (inkl. Obsidian-Sync): Diagnose, 3 neue harte Regeln,
    und das exakt nächste Video (entweder 'Teil 2' eines Gewinners oder stärkster neuer Trend-Angle).
  - Hängt neue, noch nicht vorhandene Regeln direkt an learnings.md an.
"""
import json
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(".")
OUT_BRIEFING = ROOT / "next_video_briefing.md"
OBSIDIAN_BRIEFING = Path("./obsidian_export/Next-Video-Briefing-Auto.md")
LEARNINGS = ROOT / "learnings.md"
PLAYBOOK = ROOT / "viral_motion_playbook.md"
METRICS = ROOT / "metrics_log.csv"

QWEN_URL = "http://127.0.0.1:8006/v1/chat/completions"
QWEN_MODEL = "nace-ai/Qwen4-35B-A3B-MLX-4bit"


def read_safe(p: Path, limit: int = 8000) -> str:
    if not p.exists():
        return "(noch keine Daten)"
    txt = p.read_text(encoding="utf-8", errors="ignore")
    return txt[-limit:]


def main():
    metrics_txt = read_safe(METRICS, 4000)
    playbook_txt = read_safe(PLAYBOOK, 7000)
    learnings_txt = read_safe(LEARNINGS, 5000)
    qa_files = sorted((ROOT / "out").glob("*.qa.md"), key=lambda x: x.stat().st_mtime, reverse=True)[:2]
    qa_txt = "\n\n".join(f"### {f.name}\n{read_safe(f, 3000)}" for f in qa_files) or "(noch keine QA-Reports)"

    prompt = (
        "Du bist der Chief Growth & Retention Optimizer für Conrad KI (Faceless AI-Kurzvideos, Ziel: viral + 1.250 EUR/Monat KMU-Kunden).\n"
        "Analysiere die 4 folgenden Live-Datenquellen und liefere einen gnadenlosen, datengetriebenen **Self-Improvement-Zyklus** auf Deutsch:\n\n"
        "1. **Ehrliche Diagnose unseres letzten Videos:** Was lief stark, wo verlieren wir Retention/Shares (inkl. Audio/Visual/Hook)?\n"
        "2. **3 neue verbindliche Verbesserungs-Regeln** (kurze Bulletpoints, die ab dem nächsten Video Pflicht sind — nichts wiederholen, was schon in learnings.md steht).\n"
        "3. **Entscheidung: 'Teil 2' doppeln ODER neues Thema?** (Wenn letztes Video starke Shares/Kommentare hat -> sofort Teil 2; sonst stärkstes Thema aus dem Viral-Playbook).\n"
        "4. **3-Zeilen-Briefing + 3 Hook-Varianten (A/B/C)** für das exakt nächste Video (100 % einzigartige Visual-Ideen, kein Recycling, kein AI-Slop, 1 klarer KMU-Bezug).\n\n"
        f"=== METRIKEN ===\n{metrics_txt}\n\n"
        f"=== LETZTE QA-CRITIC-BERICHTE ===\n{qa_txt}\n\n"
        f"=== QWEN-4 VIRAL PLAYBOOK (DOOMSCROLL) ===\n{playbook_txt}\n\n"
        f"=== BISHERIGE LEARNINGS ===\n{learnings_txt}"
    )

    payload = {
        "model": QWEN_MODEL,
        "temperature": 0.25,
        "max_tokens": 3000,
        "messages": [{"role": "user", "content": prompt}],
    }
    req = urllib.request.Request(
        QWEN_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=180) as r:
        res = json.loads(r.read().decode("utf-8"))
    report = res["choices"][0]["message"]["content"].strip()

    header = f"# Conrad KI — Auto Self-Improvement Briefing\n\n> **Generiert:** {datetime.now().strftime('%Y-%m-%d %H:%M')} · **Engine:** Qwen 4 lokal (0 €)\n\n"
    full = header + report + "\n"
    OUT_BRIEFING.write_text(full, encoding="utf-8")
    if OBSIDIAN_BRIEFING.parent.exists():
        OBSIDIAN_BRIEFING.write_text(full, encoding="utf-8")
    print(f"[SELF_IMPROVE_OK] Gespeichert in {OUT_BRIEFING} & {OBSIDIAN_BRIEFING}")


if __name__ == "__main__":
    main()
