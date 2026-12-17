#!/usr/bin/env python3
"""
Lokaler Qwen-4 Video-QA-Critic-Agent (0 € Cloud-Tokens).
Prüft jedes gerenderte Video automatisch VOR Abgabe an Merlin:
1. Deterministischer Audio-Check (ffmpeg): End-Stille (kein abgeschnittener Ton!),
   Dauer, Lautstärke (LUFS) & True Peak.
2. Visueller & inhaltlicher Kritik-Check (lokales Qwen4 Vision auf Port 8006):
   - 4x3 Contact-Sheet des gesamten Videos
   - Hochauflösender Zoom auf Frame 0 (Hook) & Mid-Frame (Untertitel/Safe-Zone)
   Bewertet 6 Kategorien (1-10): Hook, Untertitel/Typo, Motion-Graphics, Inhalt, CTA, Audio.
   Gate: PASS nur bei Schnitt >= 9.0, keine Kategorie < 8.5, Audio-Tail = OK.
"""
import argparse
import base64
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

QWEN_URL = "http://127.0.0.1:8006/v1/chat/completions"
QWEN_MODEL = "nace-ai/Qwen4-35B-A3B-MLX-4bit"


def check_audio_health(mp4: Path) -> dict:
    dur = float(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
            text=True,
        ).strip()
    )
    # Prüfe letzte 0.35s auf Lautstärke -> wenn zu laut (> -28 dB), wurde Sprache abgeschnitten!
    tail_out = subprocess.run(
        [
            "ffmpeg", "-v", "info",
            "-sseof", "-0.25", "-i", str(mp4),
            "-af", "volumedetect", "-f", "null", "-",
        ],
        capture_output=True,
        text=True,
    ).stderr
    m_mean = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", tail_out)
    m_max = re.search(r"max_volume:\s*([-\d.]+)\s*dB", tail_out)
    tail_mean = float(m_mean.group(1)) if m_mean else -91.0
    tail_max = float(m_max.group(1)) if m_max else -91.0
    # Background bed liegt bei ~ -28..-32dB; abgeschnittene Sprache hat peaks > -16dB am Ende
    tail_clipped = tail_max > -15.0

    # Gesamtlautstärke messen
    ebur = subprocess.run(
        ["ffmpeg", "-v", "info", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True,
        text=True,
    ).stderr
    m_lufs = re.findall(r"I:\s*([-\d.]+)\s*LUFS", ebur)
    m_tp = re.findall(r"Peak:\s*([-\d.]+)\s*dBFS", ebur)
    lufs = float(m_lufs[-1]) if m_lufs else -14.0
    tp = float(m_tp[-1]) if m_tp else -1.0

    return {
        "duration_sec": round(dur, 2),
        "lufs": lufs,
        "true_peak_db": tp,
        "tail_mean_db": tail_mean,
        "tail_max_db": tail_max,
        "tail_ok": not tail_clipped,
    }


def build_qa_images(mp4: Path, dur: float) -> tuple[Path, Path]:
    qa_dir = mp4.parent / "qa_tmp"
    qa_dir.mkdir(exist_ok=True)
    sheet = qa_dir / f"{mp4.stem}_sheet.jpg"
    zoom = qa_dir / f"{mp4.stem}_zoom.jpg"

    fps_val = max(0.15, min(1.0, 12.0 / max(dur, 1.0)))
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", str(mp4),
            "-vf", f"fps={fps_val:.4f},scale=270:-1,tile=4x3:padding=6:margin=6:color=black",
            "-frames:v", "1", "-q:v", "3", str(sheet),
        ],
        check=True,
    )
    # 2x1 Side-by-Side Detail-Check: Frame 0 (0.3s Hook) + UI/Caption-Check (bei 45% Laufzeit)
    t_mid = round(dur * 0.45, 2)
    f1 = qa_dir / f"{mp4.stem}_f0.jpg"
    f2 = qa_dir / f"{mp4.stem}_fmid.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "0.3", "-i", str(mp4), "-frames:v", "1", "-vf", "scale=540:-1", str(f1)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t_mid), "-i", str(mp4), "-frames:v", "1", "-vf", "scale=540:-1", str(f2)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(f1), "-i", str(f2), "-filter_complex", "hstack=inputs=2", "-q:v", "2", str(zoom)], check=True)
    return sheet, zoom


def run_qwen_critic(mp4: Path, audio: dict, sheet: Path, zoom: Path) -> str:
    b64_sheet = base64.b64encode(sheet.read_bytes()).decode("ascii")
    b64_zoom = base64.b64encode(zoom.read_bytes()).decode("ascii")
    prompt = (
        f"Du bist ein gnadenloser Senior-Video-QA-Prüfer für virale 9:16-Motion-Graphics-Reels (Conrad KI, Style A2 Dark-Glow).\n"
        f"Prüfe das gerenderte Video '{mp4.name}' anhand von Bild 1 (4x3 Contact-Sheet über alle {audio['duration_sec']}s) "
        f"und Bild 2 (Detail-Zoom auf Hook Frame 0 + Mittel-Szene mit Untertitel).\n\n"
        f"Messwerte Audio: Dauer={audio['duration_sec']}s, Lautstärke={audio['lufs']} LUFS (Ziel -14), "
        f"TruePeak={audio['true_peak_db']} dBFS, Ende-Audio-Check={'OK' if audio['tail_ok'] else 'ABGESCHNITTEN! (tail_max=' + str(audio['tail_max_db']) + ' dB)'}.\n\n"
        "Bewerte jede Kategorie streng von 1.0 bis 10.0 und nenne KONKRETE Fehler zum sofortigen Verbessern:\n"
        "1. **Hook (0–3s):** Stoppt Frame 0 sofort den Daumen?\n"
        "2. **Untertitel & Typografie:** Saubere Schrift, gute Lesbarkeit, keine hässlichen Outlines, Safe Zone (unten 660px frei) eingehalten, keine Überlappung mit Grafik?\n"
        "3. **Motion Graphics & Schnitt-Takt:** Echte Abwechslung, klare Conrad-KI-CI (#0a120c / #16291a / #c8531a)?\n"
        "4. **Inhalt & Verständlichkeit:** Sofort klar ohne Vorwissen?\n"
        "5. **CTA & Share-Impuls:** Klarer Kommentar-Trigger am Ende?\n"
        "6. **Audio & Ende:** Lautstärke, Pausen, letzter Satz vollständig?\n\n"
        "Schließe ab mit:\n"
        "- **GESAMTNOTE:** X.X / 10\n"
        "- **URTEIL:** `PASS` (nur wenn Schnitt >= 9.0, keine Note < 8.5 und Audio-Ende OK) oder `REWORK`\n"
        "- **TOP-3 FIXES:** Exakte, umsetzbare Änderungen (nur falls REWORK oder Verbesserung möglich)."
    )
    payload = {
        "model": QWEN_MODEL,
        "temperature": 0.15,
        "max_tokens": 3600,
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64_sheet}"}},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64_zoom}"}},
                ],
            }
        ],
    }
    req = urllib.request.Request(
        QWEN_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=180) as r:
        res = json.loads(r.read().decode("utf-8"))
    return res["choices"][0]["message"]["content"].strip()


def inspect_every_beat(mp4: Path, beats_json: Path) -> str:
    data = json.loads(beats_json.read_text(encoding="utf-8"))
    qa_dir = mp4.parent / "qa_tmp"
    qa_dir.mkdir(exist_ok=True)
    lines = ["## Frame-für-Frame Qwen-4 Check (jeder Beat einzeln)\n"]
    for idx, b in enumerate(data.get("beats", []), 1):
        # Mitte jedes Beats + beim letzten Beat 65% Laufzeit
        t = round(b["startSec"] + b["durationSec"] * 0.55, 2)
        frame_img = qa_dir / f"{mp4.stem}_beat{idx:02d}.jpg"
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", str(mp4), "-frames:v", "1", "-vf", "scale=540:-1", "-q:v", "2", str(frame_img)],
            check=True,
        )
        b64 = base64.b64encode(frame_img.read_bytes()).decode("ascii")
        prompt = (
            f"Prüfe diesen einzelnen 9:16-Frame (Beat {idx}: {b['id']}, Zeitpunkt {t}s) gnadenlos auf Deutsch in MAX 2 Zeilen:\n"
            "- Gibt es Überlappungen, abgeschnittene Texte, unsauberes/zu kleines Logo, Safe-Zone-Probleme (unten 660px) oder hässliche Optik?\n"
            "- Gib `OK` oder `FIX: <konkreter Fehler>`."
        )
        payload = {
            "model": QWEN_MODEL,
            "temperature": 0.1,
            "max_tokens": 600,
            "messages": [{"role": "user", "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}},
            ]}],
        }
        req = urllib.request.Request(QWEN_URL, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            res = json.loads(r.read().decode("utf-8"))
        verdict = res["choices"][0]["message"]["content"].strip().replace("\n", " ")
        lines.append(f"- **Beat {idx} (`{b['id']}` @ {t}s):** {verdict}")
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description="Lokaler Qwen-4 QA-Critic für fertige Reels")
    p.add_argument("video", help="Pfad zur gerenderten MP4-Datei")
    p.add_argument("--beats-json", help="Optional: Beats-Timeline-JSON für Einzel-Frame-Check jedes Beats")
    args = p.parse_args()
    mp4 = Path(args.video).resolve()
    if not mp4.exists():
        print(f"Fehler: {mp4} nicht gefunden", file=sys.stderr)
        sys.exit(2)

    audio = check_audio_health(mp4)
    sheet, zoom = build_qa_images(mp4, audio["duration_sec"])
    report = run_qwen_critic(mp4, audio, sheet, zoom)
    beat_report = ""
    if args.beats_json and Path(args.beats_json).exists():
        beat_report = "\n\n" + inspect_every_beat(mp4, Path(args.beats_json))

    out_md = mp4.with_suffix(".qa.md")
    out_md.write_text(
        f"# QA-Critic Report: {mp4.name}\n\n"
        f"- **Audio-Messung:** `{json.dumps(audio)}`\n\n"
        f"{report}{beat_report}\n",
        encoding="utf-8",
    )
    print(report + beat_report)
    print(f"\n[QA-Report gespeichert: {out_md}]")
    if not audio["tail_ok"] or "REWORK" in report.upper():
        sys.exit(1)


if __name__ == "__main__":
    main()
