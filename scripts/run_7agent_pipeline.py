#!/usr/bin/env python3
"""
Conrad KI — 7-AGENTEN AUTONOME CONTENT-PIPELINE (0 € Cloud-Tokens · lokal Qwen 4).
Führt Agent 1 -> Agent 2 -> Agent 3 -> Agent 4 (Auto-Rework-Loop bis >= 9.0/10!) ->
Agent 5 (Visual/Motion Storyboard + Nano-Banana Prompts) -> Agent 7 (Plattform-Copy)
vollautomatisch aus und speichert ein fertiges Produktionspaket in episodes/ep_YYYYMMDD_HHMM/.
"""
import argparse
import json
import re
import sqlite3
import time
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(".")
DB_PATH = ROOT / "viral_intelligence.db"
EPISODES_DIR = ROOT / "episodes"
EPISODES_DIR.mkdir(parents=True, exist_ok=True)
OBSIDIAN_QUEUE = Path("./obsidian_export/Auto-Produktions-Queue.md")

QWEN_URL = "http://127.0.0.1:8006/v1/chat/completions"
QWEN_MODEL = "nace-ai/Qwen4-35B-A3B-MLX-4bit"


def read_safe(p: Path, limit: int = 5000) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")[-limit:] if p.exists() else ""


def qwen_json(system_role: str, prompt: str, temperature: float = 0.3, max_tokens: int = 4500) -> dict:
    for attempt in range(3):
        payload = {
            "model": QWEN_MODEL,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "chat_template_kwargs": {"enable_thinking": False},
            "messages": [
                {"role": "system", "content": system_role},
                {"role": "user", "content": prompt},
            ],
        }
        req = urllib.request.Request(
            QWEN_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                msg = json.loads(r.read().decode("utf-8"))["choices"][0]["message"]
                raw = (msg.get("content") or "").strip()
        except Exception as exc:
            print(f"[Warn] Qwen4 Versuch {attempt+1}/3 fehlgeschlagen: {exc}", flush=True)
            time.sleep(15)
            continue
        if not raw and attempt < 2:
            max_tokens = 6500
            continue
        m = re.search(r"\{[\s\S]*\}", raw)
        if m:
            try:
                return json.loads(m.group(0))
            except Exception:
                pass
        return {"raw": raw}
    return {"raw": ""}


def get_top_outliers_context() -> str:
    if not DB_PATH.exists():
        return read_safe(ROOT / "viral_motion_playbook.md", 5000)
    conn = sqlite3.connect(DB_PATH)
    cols = {r[1] for r in conn.execute("PRAGMA table_info(viral_videos)").fetchall()}
    if "mass_appeal_score" in cols and "used_at" in cols:
        rows = conn.execute(
            "SELECT channel, title, views, outlier_score, hook_type, hook_visual, share_trigger, conrad_ki_angle "
            "FROM viral_videos WHERE used_at IS NULL AND (mass_appeal_score IS NULL OR mass_appeal_score >= 7.5) "
            "ORDER BY outlier_score DESC, views DESC LIMIT 12"
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT channel, title, views, outlier_score, hook_type, hook_visual, share_trigger, conrad_ki_angle "
            "FROM viral_videos ORDER BY outlier_score DESC, views DESC LIMIT 12"
        ).fetchall()
    conn.close()
    if not rows:
        return read_safe(ROOT / "viral_motion_playbook.md", 5000)
    return "\n".join(
        f"- @{r[0]} ({r[3]}x | {r[2]} Views): {r[1]} | Hook={r[4]} ({r[5]}) | Share={r[6]} | Idee={r[7]}"
        for r in rows
    )


def agent_1_researcher(topic_hint: str | None) -> dict:
    print("[Agent 1 — Trend & Outlier Researcher] Analysiert DB + Metriken + Self-Improvement-Briefing...", flush=True)
    outliers = get_top_outliers_context()
    metrics = read_safe(ROOT / "metrics_log.csv", 2000)
    learnings = read_safe(ROOT / "learnings.md", 3500)
    next_brief = read_safe(ROOT / "next_video_briefing.md", 2500)
    prompt = (
        f"Du bist Agent 1 (Trend & Outlier Researcher) für Conrad KI (deutscher Faceless-KI-Kanal, Ziel: Ausbruch über 200er-Pool Richtung 10k Follower + KMU-Leads).\n"
        f"{'Themen-Vorgabe: ' + topic_hint if topic_hint else 'Wähle das EINE stärkste, noch nicht produzierte Thema aus den Viral-Outliers!'}\n\n"
        f"SELF-IMPROVEMENT BRIEFING (aus letzter Auswertung — ZWINGEND BEACHTEN!):\n{next_brief}\n\n"
        f"KRITISCHE POSITIONIERUNGS-SCHNITTMEGE (NICHT IGNORIEREN!):\n"
        f"- Reine DSGVO-Belehrungen interessieren nur 3 % -> 97 % wischen weg. Reine iPhone-Spielereien bringen aber 0 KMU-Leads.\n"
        f"- VERBOTEN: generischer KI-Einheitsbrei, den man schon 100x gesehen hat.\n"
        f"- PFLICHT-SCHNITTMEGE: **Büro-/Geld-/Zeit-/KI-Alltagsschmerz, der Angestellte UND Geschäftsführer sofort triggert** (E-Mails, Rechnungen, Excel, Angebote, Steuern, konkrete KI-Workflows zum sofort Nachmachen) + **echter 10-Sekunden-Speicher-Wert**!\n\n"
        f"TOP VIRAL OUTLIERS:\n{outliers}\n\n"
        f"UNSERE LETZTEN METRIKEN:\n{metrics}\n\n"
        f"UNSERE FESTEN LEARNINGS:\n{learnings}\n\n"
        "Prüfe das Thema streng gegen den 4x-Ja-Filter (1. Juckt 8/10 normale Leute im Feed? 2. Konkreter Aha-/Nachmach-Nutzen? 3. Kein Einheitsbrei? 4. Echter Grund zum Speichern oder Kommentieren?).\n"
        "Antworte NUR als valides JSON:\n"
        '{"topic_title": "...", "one_sentence_punch": "...", "target_who_feels_seen": "...", '
        '"hard_fact_or_number": "...", "concrete_takeaway": "Was der Zuschauer in 10 Sek sofort nachmachen/mitnehmen kann", '
        '"save_or_comment_reason": "Warum jemand das speichert oder kommentiert", '
        '"share_sentence": "Das muss ich X schicken, weil...", '
        '"kmu_bridge": "Subtile Bio-/Kommentar-Brücke zu conrad-ki.com (kein B2B-Vortrag im Video!)", '
        '"filter_3x_yes": {"neu": true, "folge": true, "weiterleitbar": true, "breite_masse": true}, '
        '"inspired_by_outlier": "..."}'
    )
    return qwen_json("Du bist ein gnadenloser Viral-Research-Agent gegen Einheitsbrei. Antworte nur in präzisem JSON auf Deutsch.", prompt, 0.25)


def agent_2_hook_architect(briefing: dict) -> dict:
    print("[Agent 2 — Hook-Architect (0-1.2s Breakout)] Entwickelt 5 Streit-Hooks + filmische Frame-0-Szenen...", flush=True)
    prompt = (
        f"Du bist Agent 2 (Hook-Architect · 200er-Pool-Breakout). Unsere TikTok-Sekundenkurve zeigte: 50 % springen bis Sekunde 0:02 ab, wenn der Punch zu spät kommt.\n"
        f"PFLICHT-REGELN:\n"
        f"1. Das härteste Schock-Wort, die Zahl oder Streit-These MUSS in den allerersten 4 Wörtern (Sekunde 0,0–1,0) fallen — NULL Anlauf!\n"
        f"2. Frame 0 muss eine ECHTE FILMISCHE SZENE sein (kein Toggle, kein 'Stopp!'), sofortiger Konflikt/Paradox.\n"
        f"3. Echte Streit-These statt Erklärbär (Zuschauer muss zustimmen oder widersprechen wollen).\n\n"
        f"BRIEFING:\n{json.dumps(briefing, ensure_ascii=False)}\n\n"
        "Entwickle 5 verschiedene Hook-Varianten (Muster: 1=Schaden/Zahl sofort, 2=Streit-These, 3=Paradox, 4=Chef-Geheimnis, 5=Alltags-Schock). "
        "Bewerte jede ehrlich 1-10 und wähle den 1 klaren Sieger + 2 Trial-Reel-Alternativen.\n"
        "Antworte NUR als valides JSON:\n"
        '{"variants": [{"id": "H1", "pattern": "...", "spoken_0_3s": "...", "frame0_cinematic_scene": "...", "sound_0_1s": "...", "score": 9.2}], '
        '"winner_id": "H1", "winner_spoken": "...", "winner_frame0": "...", "trial_reel_ids": ["H2", "H3"]}'
    )
    return qwen_json("Du bist Elite-Hook-Texter für deutsche Kurzvideos. Antworte nur als JSON.", prompt, 0.35)


def agent_3_scriptwriter(briefing: dict, hooks: dict, critic_feedback: str = "") -> dict:
    print(f"[Agent 3 — Human Scriptwriter] Schreibt 25s-Loop-Breakout-Skript{' (Rework)' if critic_feedback else ''}...", flush=True)
    fb_block = f"\nKRITIK AUS RUNDE 1 (ZWINGEND BEHEBEN!):\n{critic_feedback}\n" if critic_feedback else ""
    prompt = (
        "Du bist Agent 3 (Human Scriptwriter · 25-Sekunden-Loop-Breakout-Format für ≥ 25 % Full-Watch-Rate).\n"
        "VERBOTEN (KI-Sprech): Doppelpunkt-Ansagen ('Das Problem:', 'Heißt:'), 'Studien zeigen', erfundene Prozentsätze, "
        "Moralkeule, Füllwörter ('halt', 'krass', 'echt'), 'Stopp!'.\n"
        "PFLICHT-FORMAT (STRIKT!):\n"
        "- Exakt **7 Beats**, insgesamt **65–78 Wörter** (≈ **22–28 Sekunden** bei 175 WPM — NIEMALS über 82 Wörter!).\n"
        "- Beat 1 (Hook): Härteste Zahl/Streit-These in den allerersten 4 Wörtern (Sekunde 0,0–1,0).\n"
        "- Beat 4 (Re-Hook): Harter Perspektivwechsel / 2-Frame-Flash bei Sekunde ~11.\n"
        "- Beat 6 (Share/Streit): Konkreter Weiterleit- oder Widerspruchs-Auslöser.\n"
        "- Beat 7 (Loop-CTA): Kurze, scharfe Frage (max. 10 Wörter) ODER nahtloser Loop-Satz, der direkt in Beat 1 zurückführt.\n"
        "- Alle Fakten 100 % ehrlich & alltagstauglich.\n\n"
        f"BRIEFING:\n{json.dumps(briefing, ensure_ascii=False)}\n\n"
        f"SIEGER-HOOK:\n{json.dumps({'spoken': hooks.get('winner_spoken'), 'frame0': hooks.get('winner_frame0')}, ensure_ascii=False)}\n"
        f"{fb_block}\n"
        "Antworte NUR als valides JSON:\n"
        '{"total_words": 72, "beats": [{"id": "b1_hook", "role": "Hook", "text": "...", "chunks": [["2-3 Wörter", "Akzentwort"]]}]}'
    )
    return qwen_json("Du schreibst 100 % menschliche, ultra-knappe 25-Sekunden-Breakout-Skripte. Nur JSON.", prompt, 0.3, 3000)


def agent_4_independent_critic(script: dict) -> dict:
    print("[Agent 4 — Brutaler Massen- & Anti-Einheitsbrei-Kritiker (Gate 1)] Prüft Skript gnadenlos...", flush=True)
    prompt = (
        "Du bist Agent 4 (Gnadenloser, zynischer Social-Media-Kritiker ohne Vorgeschichte). "
        "Dein einziger Job ist es, mittelmäßigen KI-Einheitsbrei zu STOPPEN, bevor er im 200er-Pool verhungert!\n"
        "Stelle dir vor, du bist ein normaler 30-jähriger Nutzer, der abends gelangweilt durch TikTok/Reels scrollt. "
        "Bewerte brutal ehrlich 1.0–10.0:\n"
        "1. hook (Stoppt der erste Satz in 0-1s wirklich den Daumen — oder wischt man sofort weg?)\n"
        "2. mass_appeal (Ist das wirklich für 8/10 normale Menschen interessant — oder nur langweiliges B2B-Gelaber?)\n"
        "3. anti_slop_takeaway (Lernt der Zuschauer etwas KONKRETES zum sofort Nachmachen/Speichern — oder ist es Einheitsbrei, den man schon 100x gesehen hat?)\n"
        "4. retention_human (65-80 Wörter / ~25s, 0 KI-Sprech, harter Re-Hook, klingt wie ein echter Mensch?)\n"
        "5. interaction_trigger (Hat der Zuschauer einen ECHTEN Grund zu speichern, zu kommentieren oder es jemandem zu schicken?)\n\n"
        "STRENGES GATE: passed=true NUR wenn average >= 9.0 UND keine Einzelnote < 8.5 UND total_words <= 82! "
        "Wenn es nach Standard-KI-Tipps klingt -> gnadenlos <= 6.5 geben und genau sagen, was neu & überraschend sein muss!\n\n"
        f"SKRIPT:\n{json.dumps(script, ensure_ascii=False)}\n\n"
        'Antworte NUR als valides JSON: {"scores": {"hook": 8.0, "mass_appeal": 8.0, "anti_slop_takeaway": 8.0, "retention_human": 8.0, "interaction_trigger": 8.0}, '
        '"average": 8.0, "passed": false, "concrete_fixes": ["..."]}'
    )
    return qwen_json("Du bist ein brutal ehrlicher Anti-Einheitsbrei-Kritiker. Nur JSON.", prompt, 0.1)


def agent_5_visual_director(briefing: dict, hooks: dict, script: dict) -> dict:
    print("[Agent 5 — Visual & Motion Director] Erstellt 7-Beat-Storyboard mit exakten beat_ids + 4 Nano-Banana Prompts...", flush=True)
    beat_ids = [b.get("id") for b in script.get("beats", [])]
    prompt = (
        "Du bist Agent 5 (Visual & Motion Director · Style A2 Dark-Glow Spotlight · taste-skill · 0 AI-Slop · 0 Recycling).\n"
        "Farb-Tokens: #0a120c Obsidian, #16291a Deep Forest, #c8531a Terracotta (einziger Akzent!), #fbfaf8 Warm Paper.\n"
        "Schrift: durchgehend DM Sans. Untertitel: bottom 815px (sauberer Drop-Shadow, KEINE schwarze Box!). Mittlerer Beat startet mit 2-Frame-Flash.\n"
        f"PFLICHT: Nutze EXAKT diese {len(beat_ids)} beat_ids aus dem Skript: {json.dumps(beat_ids)} — KEINE abweichenden IDs, KEINE Text-Dopplung mit den Untertiteln!\n"
        "Erstelle für dieses Skript:\n"
        "1. **4 brandneue, 100% einzigartige englische Nano-Banana Image-Prompts** (9:16 vertical, dark obsidian/forest shadows, terracotta rim light, "
        "clean dark space top 25% & bottom 35%, STRICTLY NO text/letters/watermarks).\n"
        f"2. **{len(beat_ids)}-Beat Visual-Storyboard** (exakt 1 Eintrag pro beat_id, max. 2-3 Punch-Wörter als overlay_short, NIE identisch mit den Untertiteln!).\n\n"
        f"BRIEFING: {briefing.get('topic_title')}\n"
        f"FRAME 0 IDEE: {hooks.get('winner_frame0')}\n"
        f"SKRIPT:\n{json.dumps(script, ensure_ascii=False)}\n\n"
        'Antworte NUR als valides JSON: {"nano_banana_prompts": [{"filename": "scene1.jpg", "prompt": "..."}], '
        '"beat_visuals": [{"beat_id": "b1_hook", "visual_type": "cinematic_image|counter|diagram|cta", "asset": "scene1.jpg", "overlay_short": "max 3 Wörter", "sfx": "sub_hit|tick|pop|none"}]}'
    )
    return qwen_json("Du bist Creative & Motion Director für High-End Dark-Glow Reels. Nur JSON.", prompt, 0.25, 3200)


def agent_7_distribution_copy(briefing: dict, script: dict) -> dict:
    print("[Agent 7 — Distribution & Copy Agent] Erstellt IG/TikTok/YT Texte + Keyword-CTA Pinned Comment...", flush=True)
    prompt = (
        "Du bist Agent 7 (Distribution Agent für Conrad KI). Erstelle plattform-spezifische deutsche Texte (0 KI-Sprech):\n"
        "- Instagram (@conradki2026): Hook-Zeile + 2 Sätze Mehrwert + Keyword-CTA ('Kommentier CHECK/WORKFLOW für die Vorlage') + EXAKT 5 deutsche Hashtags.\n"
        "- TikTok (@conrad.ki): Ultraknapp + Keyword- oder Streit-Frage + 4 deutsche Hashtags (nie #fyp/#viral).\n"
        "- YouTube Shorts (@conradki): Titel = Hook + #shorts, Beschreibung + 3 deutsche Tags.\n"
        "- Pinned Comment: Exakter Keyword-Leadmagnet oder Streit-Frage aus dem letzten Beat.\n\n"
        f"BRIEFING: {json.dumps(briefing, ensure_ascii=False)}\n"
        f"LETZTER BEAT: {json.dumps(script.get('beats', [])[-1:] if isinstance(script.get('beats'), list) else [], ensure_ascii=False)}\n\n"
        'Antworte NUR als valides JSON: {"instagram": "...", "tiktok": "...", "youtube_title": "...", "youtube_desc": "...", "pinned_comment": "..."}'
    )
    return qwen_json("Du bist Social-Media-Distribution-Experte (DE). Nur JSON.", prompt, 0.25)


def main():
    p = argparse.ArgumentParser(description="Conrad KI 7-Agenten Pipeline (lokal Qwen 4)")
    p.add_argument("--topic", help="Optional: Themen-Hinweis für Agent 1")
    args = p.parse_args()

    slug = f"ep_{datetime.now().strftime('%Y%m%d_%H%M')}"
    ep_dir = EPISODES_DIR / slug
    ep_dir.mkdir(parents=True, exist_ok=True)
    print(f"\n=== CONRAD KI 7-AGENTEN PIPELINE START: {slug} ===\n", flush=True)

    # Agent 1
    briefing = agent_1_researcher(args.topic)
    (ep_dir / "01_topic_briefing.json").write_text(json.dumps(briefing, indent=2, ensure_ascii=False), encoding="utf-8")

    # Agent 2
    hooks = agent_2_hook_architect(briefing)
    (ep_dir / "02_hooks.json").write_text(json.dumps(hooks, indent=2, ensure_ascii=False), encoding="utf-8")

    # Agent 3 <-> Agent 4 Rework-Loop (max 2 Runden)
    feedback = ""
    script = {}
    review = {}
    for rnd in range(1, 3):
        script = agent_3_scriptwriter(briefing, hooks, feedback)
        review = agent_4_independent_critic(script)
        avg = review.get("average", 0)
        passed = review.get("passed", False)
        print(f"  -> Gate 1 Runde {rnd}: Schnitt {avg}/10 | passed={passed}", flush=True)
        if passed:
            break
        feedback = "\n".join(review.get("concrete_fixes", []))
    (ep_dir / "03_script.json").write_text(json.dumps(script, indent=2, ensure_ascii=False), encoding="utf-8")
    (ep_dir / "04_script_review.json").write_text(json.dumps(review, indent=2, ensure_ascii=False), encoding="utf-8")

    # Agent 5
    storyboard = agent_5_visual_director(briefing, hooks, script)
    (ep_dir / "05_storyboard.json").write_text(json.dumps(storyboard, indent=2, ensure_ascii=False), encoding="utf-8")

    # Agent 7 Copy
    dist = agent_7_distribution_copy(briefing, script)
    (ep_dir / "06_distribution.json").write_text(json.dumps(dist, indent=2, ensure_ascii=False), encoding="utf-8")

    # Kompakte Obsidian-Queue-Zusammenfassung anhängen
    summary = (
        f"\n---\n\n## {slug} — {briefing.get('topic_title', 'Neues Video')}\n"
        f"- **Gate 1 Score:** `{review.get('average', '?')}/10` (passed: `{review.get('passed')}`)\n"
        f"- **Sieger-Hook (0–3 s):** {hooks.get('winner_spoken', '')}\n"
        f"- **Frame-0-Szene:** {hooks.get('winner_frame0', '')}\n"
        f"- **Paket-Ordner:** `{ep_dir}`\n"
    )
    if OBSIDIAN_QUEUE.parent.exists():
        if not OBSIDIAN_QUEUE.exists():
            OBSIDIAN_QUEUE.write_text("# Conrad KI — Auto-Produktions-Queue (7-Agenten-Pipeline)\n", encoding="utf-8")
        with OBSIDIAN_QUEUE.open("a", encoding="utf-8") as f:
            f.write(summary)

    print(f"\n=== PIPELINE FERTIG: {ep_dir} (Gate 1: {review.get('average')}/10) ===", flush=True)


if __name__ == "__main__":
    main()
