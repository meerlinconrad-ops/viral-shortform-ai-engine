#!/usr/bin/env python3
"""
Conrad KI — Autonome 10k-Follower Content- & Self-Improvement-Engine (0 € lokal)
Führt End-to-End aus:
  1. Self-Improvement Loop (metrics_log.csv + *.qa.md + viral_intelligence.db -> next_video_briefing.md)
  2. 7-Agenten-Pipeline (lokales Qwen 4 :8006 -> episodes/ep_YYYYMMDD_HHMM/)
  3. OmniVoice-Synthese (verriegelte Creator-Stimme, 40 Steps Beat 1 & 10, -14 LUFS)
  4. Remotion-Render (ConradKiAutoV8 -> out/<ep_id>_final.mp4)
  5. Qwen-4 Frame-für-Frame & Audio-Tail QA (qa_video_critic.py)
  6. Upload auf CDN (<YOUR_CDN_DOMAIN>/social-media/) + iCloud POSTEN-JETZT/ + 10k-Tracker
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(".")
OMNI_PY = Path("python3")
ICLOUD_DIR = Path("./out/POSTEN-JETZT")
TRACKER = ROOT / "10k_growth_tracker.json"


def run(cmd, cwd=ROOT, check=True):
    print(f"[RUN] {' '.join(map(str, cmd))}", flush=True)
    return subprocess.run(cmd, cwd=str(cwd), check=check)


def latest_episode_dir() -> Path:
    eps = sorted([p for p in (ROOT / "episodes").iterdir() if p.is_dir() and p.name.startswith("ep_")])
    if not eps:
        raise RuntimeError("Keine Episode unter episodes/ep_* gefunden.")
    return eps[-1]


def synthesize_audio(ep_dir: Path) -> Path:
    script_data = json.loads((ep_dir / "03_script.json").read_text(encoding="utf-8"))
    story_data = json.loads((ep_dir / "05_storyboard.json").read_text(encoding="utf-8"))
    brief_data = json.loads((ep_dir / "01_topic_briefing.json").read_text(encoding="utf-8"))

    visuals_by_id = {v.get("beat_id"): v for v in story_data.get("beat_visuals", [])}
    beats = script_data.get("beats", [])

    # Helper script executed inside OmniVoice venv
    synth_code = r"""
import json, subprocess, sys
from pathlib import Path
import soundfile as sf
import torch
from omnivoice import OmniVoice

root = Path(sys.argv[1])
ep_dir = Path(sys.argv[2])
ep_id = ep_dir.name
script_data = json.loads((ep_dir / "03_script.json").read_text(encoding="utf-8"))
story_data = json.loads((ep_dir / "05_storyboard.json").read_text(encoding="utf-8"))
brief_data = json.loads((ep_dir / "01_topic_briefing.json").read_text(encoding="utf-8"))
visuals_by_id = {v.get("beat_id"): v for v in story_data.get("beat_visuals", [])}

ref_wav = root / "assets" / "conrad_ki_creator_ref.wav"
ref_txt = (root / "assets" / "conrad_ki_creator_ref.txt").read_text(encoding="utf-8").strip()
tmp_dir = root / "out" / f"{ep_id}_beats"
tmp_dir.mkdir(parents=True, exist_ok=True)
out_audio = root / "public" / "audio" / "auto_v8_active.mp3"
out_json = root / "src" / "data" / "auto_v8_active.json"

device = "mps" if torch.backends.mps.is_available() else "cpu"
model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map=device, dtype=torch.float32, local_files_only=True)
vp = model.create_voice_clone_prompt(ref_audio=str(REF_WAV), ref_text=ref_txt)

try:
    from faster_whisper import WhisperModel
    w_model = WhisperModel("small", device="cpu", compute_type="int8")
except Exception:
    w_model = None

FPS = 30
concat_parts = []
timeline_beats = []
cursor_sec = 0.0
beats = script_data.get("beats", [])

for idx, b in enumerate(beats):
    bid = b.get("id", f"b{idx+1}")
    text = b.get("text", "").strip()
    is_edge = idx == 0 or idx == len(beats) - 1
    speed = 0.96 if idx == len(beats) - 1 else (1.06 if idx == 0 else 1.00)
    steps = 40 if is_edge else 36
    # Fix #5: nahtloser Replay-Loop (0.05s am Ende statt 0.75s Stille!)
    pause = 0.05 if idx == len(beats) - 1 else 0.10

    audio_list = model.generate(text=text, language="de", voice_clone_prompt=vp, speed=speed, num_step=steps)
    wav = audio_list[0].detach().cpu().float().numpy().squeeze()
    raw_wav = tmp_dir / f"{bid}_raw.wav"
    clean_wav = tmp_dir / f"{bid}_clean.wav"
    sf.write(str(raw_wav), wav, 24000)

    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(raw_wav),
        "-af", f"silenceremove=start_periods=1:start_duration=0.01:start_threshold=-42dB,apad=pad_dur={pause}",
        "-ar", "24000", "-ac", "1", str(clean_wav),
    ], check=True)
    dur = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(clean_wav)], text=True
    ).strip())

    # Fix #2: Echte Wort-Level-Timestamps via faster-whisper (Fallback: proportional nach Wortzahl)
    raw_chunks = b.get("chunks") or [[text, text.split()[0] if text else ""]]
    speak_dur = max(0.4, dur - pause)
    chunks = []
    words_ts = []
    if w_model is not None:
        try:
            segs, _ = w_model.transcribe(str(clean_wav), language="de", word_timestamps=True)
            for seg in segs:
                for w in (seg.words or []):
                    words_ts.append((float(w.start), float(w.end), w.word.strip()))
        except Exception:
            words_ts = []

    if words_ts and len(words_ts) >= len(raw_chunks):
        total_w = len(words_ts)
        chunk_w_counts = [max(1, len((p[0] if isinstance(p, list) else str(p)).split())) for p in raw_chunks]
        sum_cw = sum(chunk_w_counts)
        w_cursor = 0
        for ci, pair in enumerate(raw_chunks):
            ct = pair[0] if isinstance(pair, list) and len(pair) > 0 else str(pair)
            ch = pair[1] if isinstance(pair, list) and len(pair) > 1 else ""
            take = max(1, round((chunk_w_counts[ci] / sum_cw) * total_w))
            end_idx = total_w - 1 if ci == len(raw_chunks) - 1 else min(total_w - 1, w_cursor + take - 1)
            c_start = words_ts[min(w_cursor, total_w - 1)][0]
            c_end = words_ts[end_idx][1]
            w_cursor = min(total_w - 1, end_idx + 1)
            chunks.append({
                "start": round(cursor_sec + c_start, 3),
                "end": round(cursor_sec + max(c_start + 0.25, c_end), 3),
                "text": ct.replace(" —", "").strip(),
                "highlight": ch,
            })
    else:
        chunk_w_counts = [max(1, len((p[0] if isinstance(p, list) else str(p)).split())) for p in raw_chunks]
        sum_cw = sum(chunk_w_counts)
        acc = 0.0
        for ci, pair in enumerate(raw_chunks):
            ct = pair[0] if isinstance(pair, list) and len(pair) > 0 else str(pair)
            ch = pair[1] if isinstance(pair, list) and len(pair) > 1 else ""
            span = (chunk_w_counts[ci] / sum_cw) * speak_dur
            chunks.append({
                "start": round(cursor_sec + acc, 3),
                "end": round(cursor_sec + acc + span, 3),
                "text": ct.replace(" —", "").strip(),
                "highlight": ch,
            })
            acc += span

    sf_idx = round(cursor_sec * FPS)
    ef_idx = round((cursor_sec + dur) * FPS)
    vis = visuals_by_id.get(bid, {})
    asset_name = vis.get("asset", "")
    img_rel = f"visuals/{ep_id}/{asset_name}" if asset_name and (root / "public" / "visuals" / ep_id / asset_name).exists() else ""
    timeline_beats.append({
        "id": bid,
        "role": b.get("role", f"Beat {idx+1}"),
        "overlayShort": vis.get("overlay_short") or "",
        "image": img_rel,
        "startSec": round(cursor_sec, 3),
        "durationSec": round(dur, 3),
        "startFrame": sf_idx,
        "durationFrames": max(15, ef_idx - sf_idx),
        "chunks": chunks,
    })
    concat_parts.append(clean_wav)
    cursor_sec += dur

lst = tmp_dir / "concat.txt"
lst.write_text("\n".join(f"file '{x}'" for x in concat_parts), encoding="utf-8")
subprocess.run([
    "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
    "-af", "highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=5:release=60,loudnorm=I=-14:TP=-1:LRA=7",
    "-b:a", "192k", str(out_audio),
], check=True)

cta_overlay = visuals_by_id.get(beats[-1].get("id", ""), {}).get("overlay_short", "DEINE MEINUNG?") if beats else "DEINE MEINUNG?"
out_json.write_text(json.dumps({
    "episodeId": ep_id,
    "topicTitle": brief_data.get("topic_title", ep_id),
    "ctaBadge": cta_overlay.upper(),
    "fps": FPS,
    "totalSec": round(cursor_sec, 2),
    "totalFrames": round(cursor_sec * FPS),
    "audioFile": "audio/auto_v8_active.mp3",
    "beats": timeline_beats,
}, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"[AUTO_V8_AUDIO_OK] {ep_id} ({cursor_sec:.2f}s)", flush=True)
"""
    run([str(OMNI_PY), "-c", synth_code, str(ROOT), str(ep_dir)])
    return ROOT / "src" / "data" / "auto_v8_active.json"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--episode-dir", default="", help="Optional: bestehende Episode rendern statt neu zu generieren")
    parser.add_argument("--skip-upload", action="store_true")
    args = parser.parse_args()

    print("=== [1/6] Self-Improvement Loop ===", flush=True)
    run(["python3", "scripts/self_improve_loop.py"], check=False)

    if args.episode_dir:
        ep_dir = Path(args.episode_dir)
    else:
        print("=== [2/6] 7-Agenten-Pipeline (lokales Qwen 4) ===", flush=True)
        run(["python3", "scripts/run_7agent_pipeline.py"])
        ep_dir = latest_episode_dir()

    ep_id = ep_dir.name
    print(f"=== [3/6] OmniVoice-Synthese für {ep_id} ===", flush=True)
    beats_json = synthesize_audio(ep_dir)

    out_mp4 = ROOT / "out" / f"{ep_id}_final.mp4"
    print(f"=== [4/6] Remotion-Render -> {out_mp4.name} ===", flush=True)
    run([
        "npx", "remotion", "render", "src/index.ts", "ConradKiAutoV8",
        str(out_mp4), "--codec=h264", "--crf=18", "--pixel-format=yuv420p", "--concurrency=6",
    ])

    print("=== [5/6] Qwen-4 Frame-für-Frame & Audio-Tail QA ===", flush=True)
    qa_proc = run(["python3", "scripts/qa_video_critic.py", str(out_mp4), "--beats-json", str(beats_json)], check=False)

    cdn_url = f"https://<YOUR_CDN_DOMAIN>/social-media/{out_mp4.name}"
    if qa_proc.returncode != 0:
        print(f"[QA_GATE_BLOCKED] QA fehlgeschlagen (rc={qa_proc.returncode}) — POSTEN-JETZT/aktuell.mp4 wird NICHT überschrieben!", flush=True)
    elif not args.skip_upload:
        print("=== [6/6] Upload CDN + iCloud POSTEN-JETZT ===", flush=True)
        run(["scp", str(out_mp4), f"root@<YOUR_SERVER_IP>:/opt/matrix-gateway/social-media/{out_mp4.name}"])
        run(["ssh", "-o", "BatchMode=yes", "root@<YOUR_SERVER_IP>", f"chmod a+r /opt/matrix-gateway/social-media/{out_mp4.name}"])
        ICLOUD_DIR.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out_mp4, ICLOUD_DIR / "aktuell.mp4")

        dist = json.loads((ep_dir / "06_distribution.json").read_text(encoding="utf-8"))
        txt = (
            f"=== {ep_id} ===\n\n"
            f"[INSTAGRAM @conradki2026]\n{dist.get('instagram','')}\n\n"
            f"[TIKTOK @conrad.ki]\n{dist.get('tiktok','')}\n\n"
            f"[YOUTUBE SHORTS @conradki]\nTitel: {dist.get('youtube_title','')}\n{dist.get('youtube_desc','')}\n"
        )
        (ICLOUD_DIR / "aktuell_text.txt").write_text(txt, encoding="utf-8")

    # Update 10k tracker
    tracker = {"goal_followers_per_platform": 10000, "episodes": []}
    if TRACKER.exists():
        tracker = json.loads(TRACKER.read_text(encoding="utf-8"))
    tracker["episodes"].append({
        "episode_id": ep_id,
        "created_at": datetime.now().isoformat(),
        "mp4": str(out_mp4),
        "cdn_url": cdn_url,
        "qa_exit_code": qa_proc.returncode,
    })
    TRACKER.write_text(json.dumps(tracker, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[AUTO_10K_DONE] {ep_id} | CDN: {cdn_url} | QA_RC={qa_proc.returncode}", flush=True)


if __name__ == "__main__":
    main()
