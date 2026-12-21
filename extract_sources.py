"""Manba fayllar (.docx va .pdf) ichidagi matnni to'liq o'qib, manba_matn/ papkasiga .txt qilib saqlaydi."""
import subprocess
import sys
from pathlib import Path

REQUIRED = {"docx": "python-docx", "pdfplumber": "pdfplumber"}
for module, package in REQUIRED.items():
    try:
        __import__(module)
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", package])

import docx  # noqa: E402
import pdfplumber  # noqa: E402

BASE = Path(__file__).parent
SRC = BASE / "manba_fayllar"
OUT = BASE / "manba_matn"
OUT.mkdir(exist_ok=True)


def read_docx(path: Path) -> str:
    d = docx.Document(path)
    lines = [p.text for p in d.paragraphs if p.text.strip()]
    for t_i, table in enumerate(d.tables, 1):
        lines.append(f"\n--- TABLE {t_i} ---")
        for row in table.rows:
            cells = [c.text.strip().replace("\n", " ") for c in row.cells]
            lines.append(" | ".join(cells))
    return "\n".join(lines)


def read_pdf(path: Path) -> str:
    lines = []
    with pdfplumber.open(path) as pdf:
        for i, page in enumerate(pdf.pages, 1):
            lines.append(f"\n--- PAGE {i} ---")
            lines.append(page.extract_text() or "")
            for t_i, table in enumerate(page.extract_tables(), 1):
                lines.append(f"--- PAGE {i} TABLE {t_i} ---")
                for row in table:
                    lines.append(" | ".join((c or "").replace("\n", " ") for c in row))
    return "\n".join(lines)


for f in sorted(SRC.iterdir()):
    if f.suffix.lower() == ".docx":
        text = read_docx(f)
    elif f.suffix.lower() == ".pdf":
        text = read_pdf(f)
    else:
        continue
    (OUT / f"{f.stem}.txt").write_text(text, encoding="utf-8")
    print(f"OK: {f.name} -> {len(text)} belgi")
