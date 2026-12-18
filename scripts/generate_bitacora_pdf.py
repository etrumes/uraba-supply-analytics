#!/usr/bin/env python3
"""Generate BITACORA-Y-GUIA-PASO-A-PASO.pdf from markdown source."""
from pathlib import Path

from fpdf import FPDF

ROOT = Path(__file__).resolve().parents[1]
MD_PATH = ROOT / "docs" / "BITACORA-Y-GUIA-PASO-A-PASO.md"
OUT_PATH = ROOT / "docs" / "BITACORA-Y-GUIA-PASO-A-PASO.pdf"
FONT_DIR = Path(r"C:\Windows\Fonts")


def norm(text: str) -> str:
    replacements = {
        "\u2014": "-",
        "\u2013": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


class BitacoraPDF(FPDF):
    def footer(self) -> None:
        self.set_y(-15)
        self.set_font("Arial", "", 8)
        self.cell(
            0,
            10,
            f"Uraba Supply Analytics - Pagina {self.page_no()}",
            align="C",
        )


def main() -> None:
    pdf = BitacoraPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_font("Arial", "", str(FONT_DIR / "arial.ttf"))
    pdf.add_font("Arial", "B", str(FONT_DIR / "arialbd.ttf"))
    pdf.add_font("Arial", "I", str(FONT_DIR / "ariali.ttf"))
    pdf.add_page()
    pdf.set_font("Arial", size=10)
    width = pdf.epw
    in_code = False

    def emit(text: str, h: float = 5, size: int | None = None, style: str = "") -> None:
        if size is not None:
            pdf.set_font("Arial", style, size)
        safe = norm(text).replace("\t", " ")
        if not safe.strip():
            return
        pdf.multi_cell(width, h, safe)
        if size is not None:
            pdf.set_font("Arial", size=10)

    for raw in MD_PATH.read_text(encoding="utf-8").splitlines():
        line = norm(raw.rstrip())
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            pdf.set_font("Arial", "", 8)
            pdf.multi_cell(width, 4, "  " + line)
            pdf.set_font("Arial", size=10)
            continue
        if not line.strip():
            pdf.ln(3)
            continue
        if line.startswith("# "):
            pdf.ln(4)
            pdf.set_font("Arial", "B", 16)
            pdf.multi_cell(width, 8, line[2:].strip())
            pdf.set_font("Arial", size=10)
            pdf.ln(2)
            continue
        if line.startswith("## "):
            pdf.ln(3)
            pdf.set_font("Arial", "B", 13)
            pdf.multi_cell(width, 7, line[3:].strip())
            pdf.set_font("Arial", size=10)
            pdf.ln(1)
            continue
        if line.startswith("### "):
            pdf.ln(2)
            pdf.set_font("Arial", "B", 11)
            pdf.multi_cell(width, 6, line[4:].strip())
            pdf.set_font("Arial", size=10)
            continue
        if line.startswith("---"):
            pdf.ln(2)
            pdf.set_draw_color(180, 180, 180)
            y = pdf.get_y()
            pdf.line(10, y, 200, y)
            pdf.ln(4)
            continue
        if line.startswith("|"):
            pdf.set_font("Arial", "", 7)
            pdf.multi_cell(width, 4, line.replace("|", " ").strip())
            pdf.set_font("Arial", size=10)
            continue
        if line.startswith("- [ ]") or line.startswith("- [x]"):
            emit("  " + line.strip())
            continue
        if line.startswith("- ") or line.startswith("* "):
            emit("  - " + line[2:].strip())
            continue
        if len(line) > 2 and line[0].isdigit() and ". " in line[:4]:
            emit("  " + line.strip())
            continue
        clean = line.replace("**", "").replace("`", "")
        emit(clean)

    pdf.output(str(OUT_PATH))
    print(f"Wrote {OUT_PATH} ({OUT_PATH.stat().st_size} bytes)")


if __name__ == "__main__":
    main()