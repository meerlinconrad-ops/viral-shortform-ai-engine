#!/usr/bin/env python3
"""
Conrad KI 24/7 VIRAL-OUTLIER-RADAR & INTELLIGENCE DATABASE (0 € Cloud-Tokens · lokal Qwen 4).
Merlins unfairer Vorteil:
1. OUTLIER-DETEKTOR: Scannt alle Kanäle in reference_channels.txt, berechnet den Median-View-Wert
   pro Kanal und analysiert gezielt ECHTE GEWINNER (Outlier-Score >= 1.8x Median oder Top-5).
2. BREAKING-NEWS & CROSS-NICHE-RADAR: Durchsucht aktuelle YouTube-Shorts-Trends (KI + Geld/Jobs/
   Datenschutz/Automatisierung/Business) nach schnell steigenden Themen der letzten Tage.
3. STRUKTURIERTE SQLITE-DATENBANK (viral_intelligence.db): Speichert jedes Video mit
   Outlier-Score, Hook-Typ, Hook-Visual, Pacing, Farben, Ikonografie, Typo, Share-Trigger &
   fertiger Conrad-KI-Adaption — durchsuchbar für Hermes & Antigravity!
4. OBSIDIAN LIVE-DASHBOARD: Aktualisiert automatisch Viral-Radar-Dashboard.md im Vault.
"""
import base64
import json
import re
import sqlite3
import statistics
import subprocess
import time
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(".")
REEL_DIR = ROOT / "reference_reels"
REEL_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = ROOT / "viral_intelligence.db"
CHANNELS_FILE = ROOT / "reference_channels.txt"
OBSIDIAN_DASH = Path("./obsidian_export/Viral-Radar-Dashboard.md")

QWEN_URL = "http://127.0.0.1:8006/v1/chat/completions"
QWEN_MODEL = "nace-ai/Qwen4-35B-A3B-MLX-4bit"

TREND_QUERIES = [
    "ytsearch12:KI tools deutsch shorts 2026",
    "ytsearch12:ChatGPT trick deutsch shorts",
    "ytsearch12:KI hack alltag deutsch shorts",
    "ytsearch12:ChatGPT prompt trick deutsch shorts",
    "ytsearch12:iPhone versteckte funktion shorts deutsch",
    "ytsearch12:versteckte website trick deutsch shorts",
    "ytsearch12:Geld sparen KI trick deutsch shorts",
    "ytsearch12:Produktivität hack deutsch shorts",
    "ytsearch12:psychologie trick alltag deutsch shorts",
    "ytsearch12:Automatisierung zeit sparen deutsch shorts",
    "ytsearch12:KI ersetzt Jobs deutsch shorts",
    "ytsearch12:AI agents automation shorts viral",
    "ytsearch12:Claude AI news shorts",
    "ytsearch12:n8n AI automation shorts",
    "ytsearch12:AI workflow hack viral shorts",
    "ytsearch12:free AI tools 2026 shorts",
    "ytsearch12:Claude vs ChatGPT shorts",
    "ytsearch12:faceless shorts viral AI",
]


def init_db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS viral_videos (
            video_id TEXT PRIMARY KEY,
            url TEXT,
            channel TEXT,
            title TEXT,
            views INTEGER,
            channel_median INTEGER,
            outlier_score REAL,
            duration_sec REAL,
            source_type TEXT,
            hook_type TEXT,
            hook_visual TEXT,
            pacing_sec REAL,
            colors TEXT,
            iconography TEXT,
            typo_style TEXT,
            share_trigger TEXT,
            conrad_ki_angle TEXT,
            raw_analysis TEXT,
            analyzed_at TEXT
        )
        """
    )
    existing_cols = {r[1] for r in conn.execute("PRAGMA table_info(viral_videos)").fetchall()}
    for col, ctype in [
        ("spoken_hook_0_3s", "TEXT"),
        ("save_trigger", "TEXT"),
        ("comment_bait", "TEXT"),
        ("mass_appeal_score", "REAL"),
        ("sound_design", "TEXT"),
        ("upload_date", "TEXT"),
        ("used_at", "TEXT"),
    ]:
        if col not in existing_cols:
            conn.execute(f"ALTER TABLE viral_videos ADD COLUMN {col} {ctype}")
    conn.commit()
    return conn


def qwen_chat(messages: list, max_tokens: int = 2400) -> str:
    payload = {
        "model": QWEN_MODEL,
        "temperature": 0.2,
        "max_tokens": max_tokens,
        "chat_template_kwargs": {"enable_thinking": False},
        "messages": messages,
    }
    req = urllib.request.Request(
        QWEN_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=180) as r:
        res = json.loads(r.read().decode("utf-8"))
    return res["choices"][0]["message"]["content"].strip()


def load_channels() -> list[str]:
    if not CHANNELS_FILE.exists():
        return []
    return [
        line.strip()
        for line in CHANNELS_FILE.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]


def channel_handle(url: str) -> str:
    m = re.search(r"@([A-Za-z0-9_.-]+)", url)
    return m.group(1) if m else "trend"


def scan_channel_outliers(channel_url: str, pool: int = 60) -> list[dict]:
    out = subprocess.check_output(
        [
            "yt-dlp", "--flat-playlist", "--no-warnings",
            "--playlist-end", str(pool),
            "--print", "%(view_count)s\t%(id)s\t%(title)s",
            channel_url,
        ],
        text=True,
        timeout=90,
    )
    rows = []
    for line in out.strip().splitlines():
        parts = line.split("\t", 2)
        if len(parts) == 3:
            v_str, vid_id, title = parts
            views = int(v_str) if v_str.isdigit() else 0
            if vid_id.strip():
                rows.append({"id": vid_id.strip(), "title": title.strip(), "views": views})
    if not rows:
        return []
    valid_views = [r["views"] for r in rows if r["views"] > 0]
    median = int(statistics.median(valid_views)) if valid_views else 1
    for r in rows:
        r["median"] = median
        r["outlier_score"] = round(r["views"] / max(median, 1), 2) if r["views"] > 0 else 1.0
        r["url"] = f"https://www.youtube.com/shorts/{r['id']}"
        r["channel"] = channel_handle(channel_url)
        r["source_type"] = "channel_outlier"
    rows.sort(key=lambda x: (x["outlier_score"], x["views"]), reverse=True)
    # Nur echte Gewinner: Outlier >= 1.8x ODER Top 8 des Kanals (bis 15 pro Kanal)
    outliers = [r for r in rows if r["outlier_score"] >= 1.8]
    return (outliers if len(outliers) >= 5 else rows[:8])[:15]


def scan_breaking_trends() -> list[dict]:
    found = []
    for q in TREND_QUERIES:
        try:
            out = subprocess.check_output(
                [
                    "yt-dlp", "--flat-playlist", "--no-warnings",
                    "--print", "%(view_count)s\t%(id)s\t%(channel)s\t%(title)s",
                    q,
                ],
                text=True,
                timeout=60,
            )
            for line in out.strip().splitlines():
                parts = line.split("\t", 3)
                if len(parts) == 4:
                    v_str, vid_id, ch, title = parts
                    views = int(v_str) if v_str.isdigit() else 0
                    if vid_id.strip() and views >= 15000:
                        found.append({
                            "id": vid_id.strip(),
                            "url": f"https://www.youtube.com/watch?v={vid_id.strip()}",
                            "channel": ch.strip() or "trending",
                            "title": title.strip(),
                            "views": views,
                            "median": 10000,
                            "outlier_score": round(views / 10000.0, 2),
                            "source_type": "breaking_trend",
                        })
        except Exception:
            continue
    found.sort(key=lambda x: x["views"], reverse=True)
    return found[:12]


def download_and_sheet(url: str, slug: str) -> tuple[Path, float, int, str, str]:
    tmp_mp4 = REEL_DIR / f"{slug}.mp4"
    tmp_wav = REEL_DIR / f"{slug}_12s.wav"
    sheet = REEL_DIR / f"{slug}.sheet.jpg"
    real_views = 0
    upload_date = ""
    transcript_12s = ""
    try:
        # Echte View-Zahlen & Upload-Datum direkt holen (löst 0-Views-Bug bei --flat-playlist!)
        try:
            meta_raw = subprocess.check_output(
                ["yt-dlp", "--no-warnings", "--skip-download", "--print", "%(view_count)s\t%(upload_date)s", url],
                text=True,
                timeout=30,
            ).strip().splitlines()[0]
            mp = meta_raw.split("\t")
            if len(mp) >= 1 and mp[0].isdigit():
                real_views = int(mp[0])
            if len(mp) >= 2:
                upload_date = mp[1].strip()
        except Exception:
            pass

        subprocess.run(
            [
                "yt-dlp", "-q", "--no-warnings",
                "-f", "b[height<=720]/bv*[height<=720]+ba/b",
                "--merge-output-format", "mp4",
                "--match-filter", "duration <= 95",
                "-o", str(tmp_mp4),
                url,
            ],
            check=True,
            timeout=90,
        )
        if not tmp_mp4.exists():
            raise RuntimeError("Übersprungen (>95s oder nicht geladen)")
        dur = float(
            subprocess.check_output(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(tmp_mp4)],
                text=True,
                timeout=20,
            ).strip()
        )
        # Erste 12 Sekunden Audio extrahieren & lokal mit mlx_whisper transkribieren (echter 0-3s Hook!)
        try:
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-i", str(tmp_mp4), "-t", "12", "-ar", "16000", "-ac", "1", str(tmp_wav)],
                check=True,
                timeout=20,
            )
            import mlx_whisper
            t_res = mlx_whisper.transcribe(str(tmp_wav), path_or_hf_repo="mlx-community/whisper-small-mlx")
            transcript_12s = (t_res.get("text") or "").strip()[:320]
        except Exception:
            transcript_12s = ""

        fps_val = max(0.15, min(1.0, 12.0 / max(dur, 1.0)))
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", str(tmp_mp4),
                "-vf", f"fps={fps_val:.4f},scale=270:-1,tile=4x3:padding=6:margin=6:color=black",
                "-frames:v", "1", "-q:v", "3", str(sheet),
            ],
            check=True,
            timeout=45,
        )
        return sheet, round(dur, 1), real_views, upload_date, transcript_12s
    finally:
        if tmp_mp4.exists():
            tmp_mp4.unlink(missing_ok=True)
        if tmp_wav.exists():
            tmp_wav.unlink(missing_ok=True)


def analyze_structured(sheet: Path, item: dict, dur: float, transcript_12s: str = "") -> dict:
    b64 = base64.b64encode(sheet.read_bytes()).decode("ascii")
    trans_block = f"ECHTES TRANSKRIPT (erste 12 Sekunden): \"{transcript_12s}\"\n" if transcript_12s else ""
    prompt = (
        f"Analysiere dieses 4x3 Contact-Sheet des viralen Outlier-Videos '{item['title']}' "
        f"von @{item['channel']} ({item['views']} Views, Outlier {item['outlier_score']}x, {dur}s).\n"
        f"{trans_block}"
        "Antworte AUSSCHLIESSLICH als valides JSON-Objekt auf Deutsch mit exakt diesen Schlüsseln:\n"
        '{"hook_type": "z.B. Hack/Paradox/Zahl/Beweis/Streit", '
        '"hook_visual": "konkrete Szene in Frame 0-1", '
        '"spoken_hook_0_3s": "echter 0-3s Eröffnungssatz aus Transkript/Screen (nicht erfinden!)", '
        '"pacing_sec": 2.2, '
        '"colors": "dominante Farben + Akzent", '
        '"iconography": "Figuren, Icons, UI, Objekte", '
        '"typo_style": "Position, Größe, Kontrast, Wortzahl", '
        '"sound_design": "visuell ablesbares Tempo & Schnittrhythmus", '
        '"save_trigger": "warum normale Leute dieses Video als Bookmark speichern", '
        '"comment_bait": "welcher Streitpunkt oder welche Frage Kommentare auslöst", '
        '"mass_appeal_score": 8.5, '
        '"share_trigger": "warum Leute es weiterschicken", '
        '"conrad_ki_angle": "1 konkretes deutsches 25s-Video-Konzept in der Schnittmenge BREITE MASSE + KI/GELD/ZEIT/ARBEIT (KEINE fremden Themen wie Schokolade!) + erster Satz"}'
    )
    raw = qwen_chat(
        [{"role": "user", "content": [
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}},
        ]}],
        max_tokens=2200,
    )
    m = re.search(r"\{[\s\S]*\}", raw)
    data = {}
    if m:
        try:
            data = json.loads(m.group(0))
        except Exception:
            pass
    try:
        mass_score = float(data.get("mass_appeal_score", 7.0))
    except Exception:
        mass_score = 7.0
    return {
        "hook_type": str(data.get("hook_type", ""))[:120],
        "hook_visual": str(data.get("hook_visual", ""))[:300],
        "spoken_hook_0_3s": str(data.get("spoken_hook_0_3s", ""))[:240],
        "pacing_sec": float(data.get("pacing_sec", 2.5)) if str(data.get("pacing_sec", "")).replace(".", "", 1).isdigit() else 2.5,
        "colors": str(data.get("colors", ""))[:200],
        "iconography": str(data.get("iconography", ""))[:250],
        "typo_style": str(data.get("typo_style", ""))[:250],
        "sound_design": str(data.get("sound_design", ""))[:200],
        "save_trigger": str(data.get("save_trigger", ""))[:250],
        "comment_bait": str(data.get("comment_bait", ""))[:250],
        "mass_appeal_score": mass_score,
        "share_trigger": str(data.get("share_trigger", ""))[:250],
        "conrad_ki_angle": str(data.get("conrad_ki_angle", ""))[:400],
        "raw": raw,
    }


def export_obsidian_dashboard(conn: sqlite3.Connection) -> None:
    cur = conn.cursor()
    total = cur.execute("SELECT COUNT(*) FROM viral_videos").fetchone()[0]
    top_outliers = cur.execute(
        "SELECT channel, title, views, outlier_score, hook_type, hook_visual, share_trigger, conrad_ki_angle, url "
        "FROM viral_videos ORDER BY outlier_score DESC, views DESC LIMIT 20"
    ).fetchall()
    recent = cur.execute(
        "SELECT analyzed_at, channel, title, views, outlier_score, conrad_ki_angle "
        "FROM viral_videos ORDER BY analyzed_at DESC LIMIT 10"
    ).fetchall()

    lines = [
        "# Conrad KI — 24/7 Viral-Outlier-Radar (Live SQLite Datenbank)",
        "",
        f"> **Stand:** {datetime.now().strftime('%Y-%m-%d %H:%M')} · **Strukturierte Outlier-Videos in DB:** `{total}` · **Kosten:** `0 €` (lokal Qwen 4)",
        f"> **Datenbank:** `./viral_intelligence.db`",
        "",
        "## Top 20 stärkste Viral-Outliers (höchster Multiplikator über Kanal-Median)",
        "",
        "| Outlier | Kanal | Views | Hook-Typ | Hook-Visual (Frame 0) | Conrad-KI-Adaption |",
        "| :---: | :--- | ---: | :--- | :--- | :--- |",
    ]
    for ch, title, views, score, htype, hvis, share, angle, url in top_outliers:
        v = f"{views:,}".replace(",", ".")
        lines.append(
            f"| **{score}×** | @{ch} | {v} | {htype} | {hvis[:90].replace('|','/')} | {angle[:120].replace('|','/')} |"
        )
    lines += ["", "## Zuletzt analysierte Trends & Outliers", ""]
    for ts, ch, title, views, score, angle in recent:
        lines.append(f"- **`{ts[:16]}` · @{ch} ({score}× / {views:,} Views):** *{title[:60]}* → **Idee:** {angle}")

    if OBSIDIAN_DASH.parent.exists():
        OBSIDIAN_DASH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run_forever():
    conn = init_db()
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Conrad KI 24/7 VIRAL-OUTLIER-RADAR gestartet (DB: {DB_PATH})", flush=True)
    round_num = 0
    while True:
        round_num += 1
        queue: list[dict] = []

        # 1. Breaking AI & Cross-Niche Trends zuerst!
        print(f"[{datetime.now().strftime('%H:%M:%S')}] [Runde {round_num}] Scanne Breaking-AI & Cross-Niche Trends...", flush=True)
        queue.extend(scan_breaking_trends())

        # 2. Outlier-Scan über alle 24 Nischen-Kanäle
        for ch in load_channels():
            try:
                queue.extend(scan_channel_outliers(ch))
            except Exception as e:
                print(f"[Warn] Outlier-Scan {ch}: {e}", flush=True)

        analyzed = 0
        for item in queue:
            exists = conn.execute("SELECT 1 FROM viral_videos WHERE video_id = ?", (item["id"],)).fetchone()
            if exists:
                continue
            print(f"[{datetime.now().strftime('%H:%M:%S')}] OUTLIER {item['outlier_score']}x | @{item['channel']} | {item['views']} Views | {item['title'][:45]}", flush=True)
            try:
                sheet, dur, real_views, upload_date, transcript_12s = download_and_sheet(item["url"], f"rad_{item['id']}")
                if real_views > 0:
                    item["views"] = real_views
                    if item["median"] > 1:
                        item["outlier_score"] = round(real_views / max(item["median"], 1), 2)
                res = analyze_structured(sheet, item, dur, transcript_12s)
                conn.execute(
                    """
                    INSERT OR REPLACE INTO viral_videos
                    (video_id, url, channel, title, views, channel_median, outlier_score, duration_sec,
                     source_type, hook_type, hook_visual, pacing_sec, colors, iconography, typo_style,
                     share_trigger, conrad_ki_angle, raw_analysis, analyzed_at,
                     spoken_hook_0_3s, save_trigger, comment_bait, mass_appeal_score, sound_design, upload_date)
                    VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                    """,
                    (
                        item["id"], item["url"], item["channel"], item["title"], item["views"],
                        item["median"], item["outlier_score"], dur, item["source_type"],
                        res["hook_type"], res["hook_visual"], res["pacing_sec"], res["colors"],
                        res["iconography"], res["typo_style"], res["share_trigger"],
                        res["conrad_ki_angle"], res["raw"], datetime.now().isoformat(),
                        res["spoken_hook_0_3s"], res["save_trigger"], res["comment_bait"],
                        res["mass_appeal_score"], res["sound_design"], upload_date,
                    ),
                )
                conn.commit()
                analyzed += 1
                if analyzed % 3 == 0:
                    export_obsidian_dashboard(conn)
                time.sleep(1)
            except Exception as e:
                print(f"[Warn] Skip {item['id']}: {e}", flush=True)

        export_obsidian_dashboard(conn)
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Runde {round_num} fertig ({analyzed} neue Outliers) -> nächste Runde in 15s", flush=True)
        time.sleep(15)


if __name__ == "__main__":
    run_forever()
