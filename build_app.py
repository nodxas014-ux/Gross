"""O'quv ilovasini yig'adi: .md fayllar + audio vaqt belgilari -> Oquv_Ilovasi.html

Ishga tushirish (generate_audio.py dan keyin, xuddi shu loyiha uchun):
  python build_app.py                  # asosiy loyiha (shu papka)
  python build_app.py Amazon_Relay     # boshqa loyiha papkasi
Natija <loyiha>/Oquv_Ilovasi.html — o'sha loyihaning audio_mashqlar/ papkasi yonida turishi kerak.
Shablon (ilova/shablon.html) barcha loyihalar uchun umumiy; matnlar loyiha.json dagi "app" bo'limidan olinadi.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

from generate_audio import (CONFIG, DIALOG_FILES, DIALOG_HEAD_RE, DIALOG_VOICES, PROJECT, ROW_RE,
                            SPEAKER_RE, TIMINGS_FILE, USER_VOICE)

BASE = Path(__file__).resolve().parent
TEMPLATE = BASE / "ilova" / "shablon.html"
OUTPUT = PROJECT / "Oquv_Ilovasi.html"
GLOSSARY_FILE = CONFIG["glossary_file"]
PHRASE_SET_META = {mp3: (set_id, title) for _md, mp3, set_id, title in CONFIG["phrase_jobs"]}
DIALOG_GROUPS = dict(CONFIG["dialog_files"])


def inline(text: str) -> str:
    """Markdown inline belgilarini xavfsiz HTML ga aylantiradi."""
    text = html.escape(text.strip(), quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"`(.+?)`", r"<code>\1</code>", text)
    return text.replace("&lt;br&gt;", "<br>")


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def clean_heading(text: str) -> str:
    text = re.sub(r"^#+\s*", "", text)
    text = re.sub(r"^\d+\.\s*", "", text)
    return text.strip()


def parse_phrase_set(md_path: Path, audio_file: str, timings: list) -> dict:
    set_id, title = PHRASE_SET_META[audio_file]
    sections, intro, n = [], "", 0
    for line in md_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append({"title": inline(clean_heading(line)), "items": []})
        elif not intro and re.match(r"^\*\*[^*]+\?\*\*", line):
            intro = inline(line)
        elif ROW_RE.match(line):
            num, en, uz, note = cells(line)[:4]
            sections[-1]["items"].append({
                "id": f"{set_id[0]}{n}",
                "n": int(num.rstrip("★")),
                "orig": num.endswith("★"),
                "en": inline(en), "uz": inline(uz), "note": inline(note),
                "t": timings[n],
            })
            n += 1
    if n != len(timings):
        sys.exit(f"{md_path.name}: {n} ta ibora, lekin audioda {len(timings)} ta. Avval generate_audio.py ni ishga tushiring.")
    return {"id": set_id, "title": title, "file": audio_file, "intro": intro,
            "count": n, "sections": [s for s in sections if s["items"]]}


def parse_dialog_file(md_path: Path, timings: dict) -> tuple[list[dict], list[list[str]]]:
    dialogs, rescue = [], []
    current, block, pending_line, in_rescue = None, None, None, False
    for raw in md_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        head = DIALOG_HEAD_RE.match(line)
        if head:
            num = int(head.group(1))
            voices = DIALOG_VOICES[num]
            title = re.sub(r"^##\s+Dialog\s+\d+\s*[—-]\s*", "", line)
            pair, _, topic = title.partition(": ")
            current = {
                "n": num, "group": DIALOG_GROUPS[md_path.name],
                "pair": inline(pair), "topic": inline(topic or pair),
                "file": f"dialog_{num}.mp3", "situation": "",
                "user": next(r for r, v in voices.items() if v == USER_VOICE),
                "roles": list(voices), "items": [], "strategy": [], "keys": [], "notes": [],
            }
            dialogs.append(current)
            block, pending_line, in_rescue = "dialog", None, False
            continue
        if line.startswith("## "):
            current, in_rescue = None, "🧰" in line
            continue
        if in_rescue and line.startswith("|") and not set(line) <= set("|- "):
            row = cells(line)
            if len(row) == 2 and not row[0].startswith("🇺🇸"):
                rescue.append([inline(row[0]), inline(row[1])])
            continue
        if current is None or not line:
            continue
        if line.startswith("### "):
            block = "strategy" if "strategiya" in line else "keys" if "Eslab" in line else "other"
            continue
        if line.startswith("**Vaziyat:**"):
            current["situation"] = inline(line.replace("**Vaziyat:**", ""))
            continue
        if line.startswith("*📞"):
            current["items"].append({"type": "call", "text": inline(line.strip("*").replace("📞", ""))})
            continue
        m = SPEAKER_RE.match(line)
        if m and m.group(1) in current["roles"]:
            pending_line = {"type": "line", "sp": m.group(1), "user": m.group(1) == current["user"],
                            "en": inline(m.group(2)), "uz": ""}
            current["items"].append(pending_line)
            continue
        if line.startswith(">"):
            text = inline(line.lstrip("> "))
            if block == "dialog" and pending_line is not None and not pending_line["uz"]:
                pending_line["uz"] = text
            elif block in ("strategy", "keys", "other"):
                current["notes"].append(text)
            continue
        if line.startswith("- ") and block in ("strategy", "keys"):
            current[block].append(inline(line[2:]))

    for d in dialogs:
        lines = [it for it in d["items"] if it["type"] == "line"]
        t = timings[d["file"]]
        if len(lines) != len(t):
            sys.exit(f"Dialog {d['n']}: {len(lines)} replika, audioda {len(t)}. generate_audio.py ni qayta ishga tushiring.")
        for it, span in zip(lines, t):
            it["t"] = span
        d["duration"] = t[-1][1]
    return dialogs, rescue


def parse_glossary(md_path: Path) -> list[dict]:
    sections = []
    for line in md_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append({"title": inline(clean_heading(line)), "items": []})
        elif re.match(r"^\|\s*\d+\s*\|", line):
            _num, term, full, uz, example = cells(line)[:5]
            ex_en, _, ex_uz = example.partition("<br>")
            sections[-1]["items"].append({
                "term": inline(term.replace("**", "")), "full": "" if full in ("—", "-") else inline(full),
                "uz": inline(uz), "exEn": inline(ex_en), "exUz": inline(ex_uz),
            })
    return [s for s in sections if s["items"]]


def main() -> None:
    if not TIMINGS_FILE.exists():
        sys.exit(f"{TIMINGS_FILE.relative_to(BASE).as_posix()} topilmadi. Avval generate_audio.py ni ishga tushiring.")
    timings = json.loads(TIMINGS_FILE.read_text(encoding="utf-8"))

    phrase_sets = [parse_phrase_set(PROJECT / md, mp3, timings[mp3]) for md, mp3, *_ in CONFIG["phrase_jobs"]]
    dialogs, rescue = [], []
    for md in DIALOG_FILES:
        d, r = parse_dialog_file(PROJECT / md, timings)
        dialogs += d
        rescue += r
    glossary = parse_glossary(PROJECT / GLOSSARY_FILE)

    meta = CONFIG["app"]
    data = {"meta": meta, "phraseSets": phrase_sets, "dialogs": sorted(dialogs, key=lambda d: d["n"]),
            "rescue": rescue, "glossary": glossary}
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = TEMPLATE.read_text(encoding="utf-8")
    for key, value in (("__APP_TITLE__", meta["title"]), ("__APP_KICKER__", meta["kicker"]),
                       ("__APP_SUB__", meta["subtitle"])):
        page = page.replace(key, html.escape(value))
    page = page.replace("__APP_DATA__", payload)
    OUTPUT.write_text(page, encoding="utf-8")  # Claude artifact uchun (skelet artifact tomonidan qo'shiladi)

    # Oddiy veb-server (Vercel) va oflayn foydalanish uchun to'liq HTML hujjat
    web_file = CONFIG.get("web_file")
    if web_file:
        head, wrap, body = page.partition('<div class="wrap">')
        document = (f'<!doctype html>\n<html lang="uz">\n<head>\n{head.strip()}\n</head>\n'
                    f'<body>\n{wrap}{body.rstrip()}\n</body>\n</html>\n')
        (PROJECT / web_file).write_text(document, encoding="utf-8")
        print(f"✓ {(PROJECT / web_file).relative_to(BASE).as_posix()} (veb sayt uchun)")

    phrases = sum(s["count"] for s in phrase_sets)
    terms = sum(len(s["items"]) for s in glossary)
    print(f"✓ {OUTPUT.relative_to(BASE).as_posix()}: {phrases} ibora, {len(dialogs)} dialog, {terms} atama, "
          f"{len(rescue)} qutqaruvchi ibora ({OUTPUT.stat().st_size / 1024:,.0f} KB)")


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    main()
