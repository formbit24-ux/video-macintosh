#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Agente social FORMbit24
=======================
Controlla i canali YouTube, TikTok e Instagram di FORMbit24, analizza le
performance dei video recenti e segnala quale video conviene pubblicare.

Uso:
    python3 formbit24_social_agent.py                 # report su stdout + social_agent/report.md
    python3 formbit24_social_agent.py --max 15        # analizza 15 video per piattaforma
    python3 formbit24_social_agent.py --out report.md # percorso report personalizzato

Dipendenze: pip install yt-dlp
"""

import argparse
import datetime as dt
import json
import os
import re
import statistics
import sys
from collections import defaultdict

CHANNELS = {
    "YouTube": "https://www.youtube.com/@FormBit24/videos",
    "TikTok": "https://www.tiktok.com/@formbit24",
    "Instagram": "https://www.instagram.com/formbit24/",
}

# Temi editoriali FORMbit24 (parole chiave in italiano, non sensibili a maiuscole)
TOPIC_KEYWORDS = {
    "sicurezza": ["virus", "malware", "phishing", "wi-fi", "wifi", "password",
                  "antivirus", "privacy", "hacker", "router", "attacco", "truffa"],
    "retro_storia": ["macintosh", "windows 3.1", "floppy", "ms-dos", "fdisk",
                     "storia", "anni 80", "anni 90", "1984", "1995", "56k",
                     "netscape", "nostalgia", "una volta", "anni '80", "format"],
    "rete_spiegazioni": ["dns", "indirizzo ip", "ipv4", "ipv6", "ip ", "server",
                         "internet", "motore di ricerca", "browser", "dominio"],
    "office_produttivita": ["excel", "word", "powerpoint", "fogli", "documento"],
    "ai_digitale": ["intelligenza artificiale", " ia ", "ai ", "chatgpt",
                    "algoritmo", "etica"],
}

DEFAULT_QUEUE = [
    {"titolo": "Come capire se il tuo Wi-Fi è violato (e come difenderti in 2 minuti)", "tema": "sicurezza"},
    {"titolo": "Cos'è il phishing? L'email che finge di essere la tua banca", "tema": "sicurezza"},
    {"titolo": "La password di 8 caratteri si viola in ore: come farne una indistruttibile", "tema": "sicurezza"},
    {"titolo": "Cos'è il dark web? E i tuoi dati ci sono davvero?", "tema": "sicurezza"},
    {"titolo": "Perché il tuo PC si scalda così tanto? 5 errori che tutti fanno", "tema": "office_produttivita"},
    {"titolo": "Il modem 56k: quel suono che nessuno dimentica", "tema": "retro_storia"},
    {"titolo": "Come si installava un programma nel 1995?", "tema": "retro_storia"},
    {"titolo": "Prima di Google: come si cercava qualcosa su internet?", "tema": "rete_spiegazioni"},
]


def classify_topic(title):
    t = " " + title.lower() + " "
    for topic, kws in TOPIC_KEYWORDS.items():
        for kw in kws:
            if kw in t:
                return topic
    return "altro"


def days_since(date_str):
    if not date_str:
        return 7.0
    try:
        d = dt.datetime.strptime(date_str, "%Y%m%d").date()
        return max((dt.date.today() - d).days, 1)
    except Exception:
        return 7.0


def collect_platform(name, url, max_videos):
    """Estrae i metadati degli ultimi video di una piattaforma via yt-dlp."""
    try:
        from yt_dlp import YoutubeDL
    except ImportError:
        print("!! yt-dlp non installato: pip install yt-dlp", file=sys.stderr)
        return {"stato": "errore", "motivo": "yt-dlp mancante", "video": []}

    opts = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "playlistend": max_videos,
        "noplaylist": False,
        "socket_timeout": 30,
        "retries": 2,
    }
    try:
        with YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=False)
    except Exception as exc:  # noqa: BLE001
        motivo = str(exc).splitlines()[0]
        motivo = re.sub(r"^ERROR:\s*", "", motivo)
        motivo = re.sub(r"\s*\(caused by.*$", "", motivo)
        motivo = motivo[:120]
        return {"stato": "non disponibile", "motivo": motivo, "video": []}

    videos = []
    for e in info.get("entries") or []:
        if not e:
            continue
        title = e.get("title") or ""
        views = e.get("view_count") or 0
        likes = e.get("like_count") or 0
        comments = e.get("comment_count") or 0
        age = days_since(e.get("upload_date"))
        videos.append({
            "piattaforma": name,
            "id": str(e.get("id") or ""),
            "titolo": title,
            "url": e.get("webpage_url") or url,
            "data": e.get("upload_date") or "",
            "giorni": age,
            "visualizzazioni": views,
            "mi_piace": likes,
            "commenti": comments,
            "velocita_gg": round(views / age, 1),
            "engagement": round((likes + comments) / views * 100, 2) if views else 0.0,
            "tema": classify_topic(title),
        })
    stato = "ok" if videos else "vuoto"
    return {"stato": stato, "motivo": "" if videos else "nessun video trovato", "video": videos}


def percentile_scores(values):
    """0-100 in base alla posizione relativa."""
    n = len(values)
    if n == 0:
        return []
    order = sorted(range(n), key=lambda i: values[i])
    out = [0.0] * n
    for rank, idx in enumerate(order):
        out[idx] = round(rank / (n - 1) * 100, 1) if n > 1 else 50.0
    return out


def score_videos(platforms):
    for name, data in platforms.items():
        vids = data["video"]
        if not vids:
            continue
        v_scores = percentile_scores([v["velocita_gg"] for v in vids])
        e_scores = percentile_scores([v["engagement"] for v in vids])
        for v, vs, es in zip(vids, v_scores, e_scores):
            v["punteggio"] = round(0.6 * vs + 0.4 * es, 1)


def topic_ranking(platforms):
    """Mediana del punteggio per tema, pesata per piattaforma (YouTube e TikTok 1.0, altri 0.5)."""
    weights = {"YouTube": 1.0, "TikTok": 1.0}
    per_topic = defaultdict(list)
    for name, data in platforms.items():
        w = weights.get(name, 0.5)
        for v in data["video"]:
            per_topic[v["tema"]].append(v["punteggio"] * w)
    ranking = []
    for topic, scores in per_topic.items():
        ranking.append({"tema": topic, "mediana": round(statistics.median(scores), 1),
                        "n_video": len(scores)})
    return sorted(ranking, key=lambda r: r["mediana"], reverse=True)


def load_queue(path):
    if os.path.exists(path):
        try:
            with open(path) as fh:
                return json.load(fh)
        except Exception:
            pass
    return DEFAULT_QUEUE


def best_publish_time(platforms):
    """Giorno/orario mediano dei video con punteggio più alto (euristica)."""
    all_v = [v for d in platforms.values() for v in d["video"] if v["punteggio"]]
    top = sorted(all_v, key=lambda v: v["punteggio"], reverse=True)[:6]
    if not top:
        return "dati insufficienti"
    giorni_it = ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"]
    giorni = []
    for v in top:
        if v["data"]:
            try:
                d = dt.datetime.strptime(v["data"], "%Y%m%d").date()
                giorni.append(giorni_it[d.weekday()])
            except Exception:
                pass
    if giorni:
        return f"i tuoi video migliori sono stati pubblicati di {statistics.mode(giorni)} (euristica sui top {len(top)})"
    return "dati insufficienti"


def build_recommendation(platforms, ranking, queue, top_n=3):
    best_topics = [r["tema"] for r in ranking if r["tema"] != "altro"][:3]
    queue_scored = []
    for item in queue:
        s = 100 - best_topics.index(item["tema"]) * 25 if item["tema"] in best_topics else 25
        queue_scored.append((s, item))
    queue_scored.sort(key=lambda x: -x[0])

    best_video = None
    for name in ("YouTube", "TikTok"):
        vids = platforms[name]["video"]
        if vids:
            cand = max(vids, key=lambda v: v["punteggio"])
            if best_video is None or cand["punteggio"] > best_video["punteggio"]:
                best_video = cand

    lines = []
    if best_topics:
        lines.append(f"Il tema più performante adesso è: {best_topics[0]}"
                     f" (seguito da {', '.join(best_topics[1:])})." if len(best_topics) > 1
                     else f"Il tema più performante adesso è: {best_topics[0]}.")
    if queue_scored:
        lines.append("")
        lines.append(f"Da pubblicare ora (top {top_n} della coda):")
        for i, (s, item) in enumerate(queue_scored[:top_n], 1):
            lines.append(f"  {i}. [{item['tema']}] {item['titolo']}")
    if best_video:
        lines.append("")
        lines.append(f"Video campione del momento: \"{best_video['titolo']}\" su {best_video['piattaforma']} "
                     f"({best_video['visualizzazioni']:,} visualizzazioni, "
                     f"{best_video['velocita_gg']:,}/giorno).".replace(",", "."))
        lines.append("Sfrutta la scia: pubblica la prossima puntata sullo stesso tema entro 48 ore.")
    return lines, queue_scored


def fmt_int(n):
    return f"{n:,}".replace(",", ".")


def build_report(platforms, ranking, queue_scored, extra_lines, max_videos):
    today = dt.date.today().strftime("%d/%m/%Y")
    L = [f"# Report agente social FORMbit24 — {today}", ""]

    L.append("## Stato piattaforme")
    L.append("")
    for name, data in platforms.items():
        if data["stato"] == "ok":
            L.append(f"- **{name}**: ok, {len(data['video'])} video analizzati")
        else:
            L.append(f"- **{name}**: {data['stato']} — {data['motivo']}")
    L.append("")

    for name in ("YouTube", "TikTok", "Instagram"):
        data = platforms[name]
        if not data["video"]:
            continue
        L.append(f"## Top video {name}")
        L.append("")
        L.append("| # | Video | Viste | Viste/gg | Eng.% | Tema | Punteggio |")
        L.append("|---|-------|-------|----------|-------|------|-----------|")
        for i, v in enumerate(sorted(data["video"], key=lambda x: -x["punteggio"])[:5], 1):
            t = (v["titolo"][:60] + "…") if len(v["titolo"]) > 60 else v["titolo"]
            L.append(f"| {i} | {t} | {fmt_int(v['visualizzazioni'])} | {fmt_int(v['velocita_gg'])} | "
                     f"{v['engagement']} | {v['tema']} | {v['punteggio']} |")
        L.append("")

    L.append("## Temi che funzionano")
    L.append("")
    for r in ranking:
        L.append(f"- {r['tema']}: mediana punteggio {r['mediana']} su {r['n_video']} video")
    L.append("")

    L.append("## Raccomandazione: cosa pubblicare adesso")
    L.append("")
    L.extend(extra_lines)
    L.append("")
    L.append(f"Orario di pubblicazione: {best_publish_time(platforms)}.")
    L.append("")
    L.append("---")
    L.append(f"Generato automaticamente da tools/social_agent/formbit24_social_agent.py (ultimi {max_videos} video per piattaforma).")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="Agente social FORMbit24")
    ap.add_argument("--max", type=int, default=12, help="video recenti da analizzare per piattaforma")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "report.md"))
    args = ap.parse_args()

    here = os.path.dirname(os.path.abspath(__file__))
    platforms = {}
    for name, url in CHANNELS.items():
        print(f"Analizzo {name}…", flush=True)
        platforms[name] = collect_platform(name, url, args.max)

    score_videos(platforms)
    ranking = topic_ranking(platforms)
    queue = load_queue(os.path.join(here, "publish_queue.json"))
    rec_lines, queue_scored = build_recommendation(platforms, ranking, queue)

    report = build_report(platforms, ranking, queue_scored, rec_lines, args.max)
    with open(args.out, "w") as fh:
        fh.write(report + "\n")

    print()
    print(report)
    print(f"\nReport salvato in {args.out}")


if __name__ == "__main__":
    main()
