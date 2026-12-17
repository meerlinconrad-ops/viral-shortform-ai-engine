#!/usr/bin/env python3
"""
48h-Feedback-Loop Tracker für Conrad KI.
Speichert Video-Metriken in data/metrics_log.json, diagnostiziert automatisch die Drop-Zone
und schlägt die konkrete Regel für learnings.md vor.
"""
import argparse
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG_PATH = ROOT / "data" / "metrics_log.json"


def diagnose(r3: float, r10: float, r30: float, shares_pct: float) -> str:
    if r3 < 75:
        return "DROP 0-3s (Hook/Frame 0 zu schwach) -> Stärkerer Pattern-Interrupt ab 0,1s & härteres Wiedererkennen im ersten Satz."
    if r10 < 55:
        return "DROP 3-10s (Brücke leer/zu langsam) -> Konsequenz oder erstes konkretes Beispiel sofort ab Sekunde 4."
    if r30 < 45:
        return "DROP 10-30s (Mitte hängt durch) -> Re-Hook + visuellen Farbwechsel bei Sekunde 15-22 einbauen."
    if shares_pct < 1.5:
        return "RETENTION STARK, SHARES SCHWACH -> Konkreten Weiterleit-Moment ('Schick das dem Kollegen...') schärfen."
    return "HIT-NIVEAU -> Hook-Muster & Thema als 3-teilige Serie skalieren!"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--id", required=True)
    p.add_argument("--platform", default="instagram")
    p.add_argument("--views", type=int, required=True)
    p.add_argument("--r3", type=float, required=True, help="Retention bei 3s in %")
    p.add_argument("--r10", type=float, required=True, help="Retention bei 10s in %")
    p.add_argument("--r30", type=float, required=True, help="Retention bei 30s in %")
    p.add_argument("--shares", type=int, default=0)
    p.add_argument("--saves", type=int, default=0)
    p.add_argument("--followers", type=int, default=0)
    args = p.parse_args()

    shares_pct = round((args.shares / max(args.views, 1)) * 100, 2)
    diag = diagnose(args.r3, args.r10, args.r30, shares_pct)

    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    data = json.loads(LOG_PATH.read_text(encoding="utf-8")) if LOG_PATH.exists() else []
    entry = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "id": args.id,
        "platform": args.platform,
        "views": args.views,
        "r3": args.r3,
        "r10": args.r10,
        "r30": args.r30,
        "shares": args.shares,
        "shares_pct": shares_pct,
        "saves": args.saves,
        "followers": args.followers,
        "diagnosis": diag,
    }
    data.append(entry)
    LOG_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[Gespeichert] {LOG_PATH}")
    print(f"[Diagnose]    {diag}")


if __name__ == "__main__":
    main()
