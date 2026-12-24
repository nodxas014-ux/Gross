"""Audio mashq fayllarini yaratadi (edge-tts — Microsoft Edge neural ovozlari).

Qaysi fayllar va ovozlar ishlatilishi loyiha papkasidagi loyiha.json da yozilgan.
Natija (loyiha papkasidagi audio_mashqlar/ ichida):
  phrase_jobs dagi har bir .md uchun bitta MP3
      — jadvallardagi faqat inglizcha iboralar, har biridan keyin 1.5 soniya pauza.
  dialog_N.mp3
      — dialog_files dagi dialoglar, har bir rol dialog_voices dagi alohida ovozda.

Ishga tushirish:
  python generate_audio.py                  # asosiy loyiha (shu papka)
  python generate_audio.py Amazon_Relay     # boshqa loyiha papkasi
  python generate_audio.py Amazon_Relay --dialog 24 25   # faqat shu dialoglar, qolgan MP3 lar o'zgarmaydi
.md fayllarni o'zgartirsangiz, skriptni qayta ishga tushiring — faqat o'zgargan gaplar
qayta yuklanadi (qolganlari .audio_cache/ papkasidan olinadi).
ffmpeg kerak emas: MP3 segmentlar to'g'ridan-to'g'ri ulanadi, pauzalar jim MP3 freymlardan yasaladi.
Pauzalar aniq bo'lishi uchun har bir gapning oxiridagi TTS qo'shgan ortiqcha jimlik kesiladi
(miniaudio bilan dekodlab o'lchanadi).
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import math
import re
import subprocess
import sys
from pathlib import Path


def ensure_package(module: str, package: str):
    try:
        return __import__(module)
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", package])
        return __import__(module)


edge_tts = ensure_package("edge_tts", "edge-tts")
miniaudio = ensure_package("miniaudio", "miniaudio")

BASE = Path(__file__).resolve().parent
ARGS = sys.argv[1:]
ONLY_DIALOGS = set()  # bo'sh — hammasi
if "--dialog" in ARGS:
    ONLY_DIALOGS = {int(n) for n in ARGS[ARGS.index("--dialog") + 1:]}
    ARGS = ARGS[:ARGS.index("--dialog")]
PROJECT = (BASE / ARGS[0]).resolve() if ARGS else BASE
CONFIG = json.loads((PROJECT / "loyiha.json").read_text(encoding="utf-8"))
OUT_DIR = PROJECT / "audio_mashqlar"
CACHE_DIR = BASE / ".audio_cache"     # barcha loyihalar uchun umumiy
TIMINGS_FILE = PROJECT / "ilova" / "audio_timings.json"  # o'quv ilovasi uchun: har bir gap qayerdan boshlanadi

PHRASE_JOBS = [(md, mp3) for md, mp3, *_ in CONFIG["phrase_jobs"]]
DIALOG_FILES = [md for md, _group in CONFIG["dialog_files"]]
# Har bir dialog uchun: rol nomi (.md dagi **Rol:**) -> ovoz
DIALOG_VOICES = {int(n): roles for n, roles in CONFIG["dialog_voices"].items()}

ANDREW = "en-US-AndrewNeural"
USER_VOICE = CONFIG.get("user_voice", ANDREW)  # o'quvchining roli shu ovozda — ilovadagi mashq rejimi uchun
PHRASE_VOICE = CONFIG.get("phrase_voice", ANDREW)
PHRASE_RATE = "-10%"      # B1 uchun biroz sekinroq
PHRASE_PAUSE = 1.5        # gaplar orasidagi jimlik (soniya) — ovoz tugashidan keyingisi boshlanguncha
DIALOG_RATE = "-5%"
DIALOG_PAUSE = 0.5        # replikalar orasidagi jimlik (telefon suhbatidek)
CALL_PAUSE = 2.0          # bitta dialog ichidagi alohida qo'ng'iroqlar orasidagi jimlik
LEAD_SILENCE = 0.3
SILENCE_THRESHOLD = 0.01  # shundan past amplituda — jimlik
TAIL_KEEP = 0.1           # ovoz tugagandan keyin qoldiriladigan zaxira (so'z oxiri kesilmasligi uchun)
CONCURRENCY = 6

# Qisqartmalar harfma-harf o'qilishi uchun (aks holda TTS "BOL" ni "bowl" deb o'qishi mumkin)
SPELL_OUT = [
    "BOL", "POD", "ETA", "TONU", "FCFS", "HOS", "ELD", "MVR", "PSP", "CDL", "OTR", "MC",
    "DOT", "DAT", "EFS", "NOA", "COI", "PO", "PPE", "RPM", "CPM", "VRID", "TQL", "SLC",
    "CSA", "OOS", "IRP", "LTL", "FTL", "FSC", "DUI", "FMCSA", "ID", "SCAC",
] + CONFIG.get("spell_out", [])
# Yolg'iz harf TTS'da artikl ("a") bo'lib o'qilmasligi uchun — fonetik alifbo qatorlarida
LETTER_NAMES = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", [
    "ay", "bee", "see", "dee", "ee", "ef", "jee", "aitch", "eye", "jay", "kay", "el", "em",
    "en", "oh", "pee", "cue", "ar", "ess", "tee", "you", "vee", "double-u", "ex", "why", "zee",
]))
REPLACEMENTS = [
    (r"^([A-Z]) — ", lambda m: LETTER_NAMES[m.group(1)] + ". "),          # "A — Alpha"
    (r"\b([A-Z]) as in\b", lambda m: LETTER_NAMES[m.group(1)] + " as in"),  # "B as in Bravo"
    (r"\bOS&D\b", "O S and D"),
    (r"\bDUIs\b", "D U I's"),
    (r"\b1099\b", "ten ninety-nine"),
    (r"\bW-?2\b", "W 2"),
    (r"\bW-9\b", "W 9"),
    (r"\bI-(\d+)\b", r"I \1"),
    (r"\b24/7\b", "twenty-four seven"),
    (r"\bTWIC\b", "twick"),
    (r"\bT-Chek\b", "T-Check"),
    (r"\bthe US\b", "the U.S."),
    (r"(\d)\s*[-–]\s*(\d)", r"\1 to \2"),        # 2-3 weeks -> 2 to 3 weeks
    (r"\b(?=[A-Z0-9]*\d)(?=[A-Z0-9]*[A-Z])[A-Z0-9]{5,}\b", lambda m: " ".join(m.group())),  # 1A7KR29X -> 1 A 7 K ...
    (r"\b([A-Z]{2,4})(\d{1,2})\b", lambda m: " ".join(m.group(1)) + " " + m.group(2)),     # DFW7 -> D F W 7
    (r"\b\d{5,}\b", lambda m: " ".join(m.group())),  # 457812 -> 4 5 7 8 1 2
    (r"&", " and "),
]

ROW_RE = re.compile(r"^\|\s*\d+★?\s*\|\s*(.+?)\s*\|")
DIALOG_HEAD_RE = re.compile(r"^##\s+Dialog\s+(\d+)")
SPEAKER_RE = re.compile(r"^\*\*([A-Za-z]+):\*\*\s+(.+)$")


def clean_markdown(text: str) -> str:
    text = re.sub(r"[*_`]", "", text)
    text = re.sub(r"[\"“”]", "", text)
    return text.strip()


def tts_normalize(text: str) -> str:
    for pattern, repl in REPLACEMENTS:
        text = re.sub(pattern, repl, text)
    for abbr in SPELL_OUT:
        text = re.sub(rf"\b{abbr}\b", " ".join(abbr), text)
    return re.sub(r"\s{2,}", " ", text).strip()


def parse_phrases(md_path: Path) -> list[str]:
    phrases = []
    for line in md_path.read_text(encoding="utf-8").splitlines():
        m = ROW_RE.match(line)
        if m:
            phrases.append(clean_markdown(m.group(1)))
    return phrases


def parse_dialogs(md_path: Path) -> dict[int, list[tuple[str, str] | float]]:
    """{dialog_raqami: [(rol, matn) yoki pauza_soniya, ...]}"""
    dialogs: dict[int, list] = {}
    current = None
    for line in md_path.read_text(encoding="utf-8").splitlines():
        head = DIALOG_HEAD_RE.match(line)
        if head:
            current = int(head.group(1))
            dialogs[current] = []
            continue
        if line.startswith("## "):
            current = None
            continue
        if current is None:
            continue
        if line.startswith("*📞") and dialogs[current]:
            dialogs[current].append(CALL_PAUSE)
            continue
        m = SPEAKER_RE.match(line)
        if m and m.group(1) in DIALOG_VOICES.get(current, {}):
            dialogs[current].append((m.group(1), clean_markdown(m.group(2))))
    return dialogs


# ---------- MP3 yordamchilari ----------

def strip_mp3_extras(data: bytes) -> bytes:
    """ID3 teg va Xing/Info freymini olib tashlaydi (ulanganda davomiylik buzilmasligi uchun)."""
    if data[:3] == b"ID3":
        size = (data[6] << 21) | (data[7] << 14) | (data[8] << 7) | data[9]
        data = data[10 + size:]
    flen = frame_length(data[:4])
    if flen and (b"Xing" in data[:flen] or b"Info" in data[:flen]):
        data = data[flen:]
    return data


def parse_header(header: bytes) -> tuple[int, int, int, int] | None:
    """(bitrate, sample_rate, samples_per_frame, frame_len) — faqat MPEG Layer III uchun."""
    if len(header) < 4 or header[0] != 0xFF or (header[1] & 0xE0) != 0xE0:
        return None
    version = (header[1] >> 3) & 0b11       # 3=MPEG1, 2=MPEG2, 0=MPEG2.5
    layer = (header[1] >> 1) & 0b11         # 1=Layer III
    if layer != 1 or version == 1:
        return None
    mpeg1 = version == 3
    bitrates = ([0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320] if mpeg1
                else [0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160])
    rates = {3: [44100, 48000, 32000], 2: [22050, 24000, 16000], 0: [11025, 12000, 8000]}
    br_idx, sr_idx = header[2] >> 4, (header[2] >> 2) & 0b11
    if br_idx in (0, 15) or sr_idx == 3:
        return None
    bitrate, sr = bitrates[br_idx] * 1000, rates[version][sr_idx]
    padding = (header[2] >> 1) & 1
    samples = 1152 if mpeg1 else 576
    return bitrate, sr, samples, (144 if mpeg1 else 72) * bitrate // sr + padding


def frame_length(header: bytes) -> int:
    info = parse_header(header)
    return info[3] if info else 0


def split_frames(data: bytes) -> list[bytes]:
    frames, pos = [], 0
    while pos + 4 <= len(data):
        flen = frame_length(data[pos:pos + 4])
        if not flen:
            break
        frames.append(data[pos:pos + flen])
        pos += flen
    return frames


def trim_segment(data: bytes) -> tuple[bytes, float, float]:
    """Segment oxiridagi ortiqcha jimlikni kesadi.

    (audio, boshidagi_jimlik_s, oxirida_qolgan_jimlik_s) qaytaradi. Faqat oxiri kesiladi:
    boshini kesish Layer III "bit reservoir" tufayli birinchi freymni buzishi mumkin.
    """
    data = strip_mp3_extras(data)
    decoded = miniaudio.mp3_read_f32(data)
    samples, sr = decoded.samples, decoded.sample_rate
    start = next((i for i, x in enumerate(samples) if abs(x) > SILENCE_THRESHOLD), 0)
    end = next((i for i in range(len(samples) - 1, -1, -1) if abs(samples[i]) > SILENCE_THRESHOLD),
               len(samples) - 1)
    frames = split_frames(data)
    spf = parse_header(frames[0][:4])[2]
    keep = min(len(frames), math.ceil((end / sr + TAIL_KEEP) * sr / spf) + 2)
    trail = max(0.0, keep * spf / sr - end / sr)
    return b"".join(frames[:keep]), start / sr, trail


def make_silence(template_header: bytes, seconds: float) -> bytes:
    """Nol to'ldirilgan Layer III freymlar dekoderda jimlik bo'lib eshitiladi."""
    bitrate, sr, samples, _ = parse_header(template_header)
    header = bytes([0xFF, template_header[1] | 0x01, template_header[2] & 0xFD, template_header[3]])
    flen = (144 if samples == 1152 else 72) * bitrate // sr
    frame = header + bytes(flen - 4)
    return frame * max(1, round(seconds * sr / samples))


# ---------- TTS ----------

async def synthesize(text: str, voice: str, rate: str, sem: asyncio.Semaphore) -> bytes:
    key = hashlib.sha1(f"{voice}|{rate}|{text}".encode("utf-8")).hexdigest()
    path = CACHE_DIR / f"{key}.mp3"
    if path.exists() and path.stat().st_size > 0:
        return path.read_bytes()
    async with sem:
        for attempt in range(4):
            try:
                data = bytearray()
                async for chunk in edge_tts.Communicate(text, voice, rate=rate).stream():
                    if chunk["type"] == "audio":
                        data.extend(chunk["data"])
                if not data:
                    raise RuntimeError("bo'sh audio qaytdi")
                tmp = path.with_suffix(".part")
                tmp.write_bytes(data)
                tmp.replace(path)
                return bytes(data)
            except Exception as exc:  # tarmoq uzilishi va h.k. — qayta urinamiz
                if attempt == 3:
                    raise RuntimeError(f"TTS xatosi ({voice}): {text!r}") from exc
                await asyncio.sleep(2 * (attempt + 1))


def assemble(out_path: Path, items: list, audio: dict) -> tuple[float, list[list[float]]]:
    """items: [gap, pauza, gap, pauza, ..., gap].

    Pauza — bir gapning ovozi tugashidan keyingisining ovozi boshlanguncha bo'lgan jimlik,
    shuning uchun segmentlar ichidagi qolgan jimlik hisobdan chiqariladi.
    (davomiylik_s, [[gap_boshi_s, gap_oxiri_s], ...]) qaytaradi.
    """
    segments, pauses = items[0::2], items[1::2]
    assert all(isinstance(s, tuple) for s in segments) and all(isinstance(p, float) for p in pauses)
    trimmed = [trim_segment(audio[s]) for s in segments]
    template = trimmed[0][0][:4]
    bitrate = parse_header(template)[0]
    parts = [make_silence(template, LEAD_SILENCE)]
    size = len(parts[0])
    times = []
    for i, (seg, _lead, trail) in enumerate(trimmed):
        parts.append(seg)
        times.append([round(size * 8 / bitrate, 3), round((size + len(seg)) * 8 / bitrate, 3)])
        size += len(seg)
        if i < len(pauses):
            gap = pauses[i] - trail - trimmed[i + 1][1]
            if gap > 0:
                parts.append(make_silence(template, gap))
                size += len(parts[-1])
    data = b"".join(parts)
    out_path.write_bytes(data)
    return len(data) * 8 / bitrate, times


async def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)
    CACHE_DIR.mkdir(exist_ok=True)

    jobs: list[tuple[str, list]] = []
    for md_name, out_name in [] if ONLY_DIALOGS else PHRASE_JOBS:
        phrases = parse_phrases(PROJECT / md_name)
        items: list = []
        for phrase in phrases:
            items += [(tts_normalize(phrase), PHRASE_VOICE, PHRASE_RATE), PHRASE_PAUSE]
        jobs.append((out_name, items[:-1]))
        print(f"{md_name}: {len(phrases)} ta ibora")

    dialogs: dict[int, list] = {}
    for md_name in DIALOG_FILES:
        dialogs.update(parse_dialogs(PROJECT / md_name))
    for num in sorted(ONLY_DIALOGS or DIALOG_VOICES):
        lines = dialogs.get(num, [])
        items = []
        for entry in lines:
            if isinstance(entry, float):
                items[-1] = entry  # replika orasidagi pauzani qo'ng'iroq pauzasiga almashtiramiz
                continue
            speaker, text = entry
            items += [(tts_normalize(text), DIALOG_VOICES[num][speaker], DIALOG_RATE), DIALOG_PAUSE]
        replicas = sum(isinstance(e, tuple) for e in lines)
        if not replicas:
            raise SystemExit(f"Dialog {num} topilmadi yoki bo'sh — {', '.join(DIALOG_FILES)} ni tekshiring.")
        jobs.append((f"dialog_{num}.mp3", items[:-1]))
        print(f"Dialog {num}: {replicas} ta replika")

    unique = list(dict.fromkeys(it for _, items in jobs for it in items if isinstance(it, tuple)))
    print(f"\nJami {len(unique)} ta noyob gap ovozlashtiriladi...")
    sem = asyncio.Semaphore(CONCURRENCY)
    done = 0

    async def run(item):
        nonlocal done
        data = await synthesize(*item, sem)
        done += 1
        if done % 50 == 0 or done == len(unique):
            print(f"  {done}/{len(unique)}")
        return item, data

    audio = dict(await asyncio.gather(*(run(it) for it in unique)))

    print("\nYaratilgan fayllar:")
    timings = json.loads(TIMINGS_FILE.read_text(encoding="utf-8")) if ONLY_DIALOGS else {}
    for out_name, items in jobs:
        seconds, timings[out_name] = assemble(OUT_DIR / out_name, items, audio)
        size_kb = (OUT_DIR / out_name).stat().st_size / 1024
        rel = (OUT_DIR / out_name).relative_to(BASE).as_posix()
        print(f"  ✓ {rel:<40} {int(seconds // 60)}:{int(seconds % 60):02d} daq  ({size_kb:,.0f} KB)")
    TIMINGS_FILE.parent.mkdir(exist_ok=True)
    TIMINGS_FILE.write_text(json.dumps(timings), encoding="utf-8")
    print(f"  ✓ {TIMINGS_FILE.relative_to(BASE).as_posix()} (o'quv ilovasi uchun vaqt belgilari)")


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    asyncio.run(main())
