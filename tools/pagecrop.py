"""Recorta trechos de páginas do livro em torno de palavras encontradas pelo OCR.

Uso: python pagecrop.py saida.png PAG:regex[:linhas_extra] [PAG:regex ...]
Cada recorte pega a linha onde a regex casa (no texto OCR com coordenadas)
mais `linhas_extra` linhas acima e abaixo; os recortes são empilhados.
"""
import io
import re
import subprocess
import sys

from PIL import Image

PDF = "/mnt/user-data/uploads/c628479a-Espen_Gaarder_Haug_-_The_Complete_Guide_to_Option_Pricing_Formulas-McGraw-Hill_2006.pdf"
DPI = 220


def render(p):
    png = subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", str(DPI), "-gray", "-png", PDF],
                         capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png))


def lines_tsv(img):
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    out = subprocess.run(["tesseract", "stdin", "stdout", "--psm", "6", "tsv"], input=buf.getvalue(),
                         capture_output=True, check=True).stdout.decode()
    rows = [r.split("\t") for r in out.splitlines()[1:]]
    lines = {}
    for r in rows:
        if len(r) < 12 or not r[11].strip():
            continue
        key = (int(r[2]), int(r[3]), int(r[4]))
        x, y, w, h = map(int, r[6:10])
        L = lines.setdefault(key, {"text": [], "top": y, "bot": y + h})
        L["text"].append(r[11])
        L["top"] = min(L["top"], y)
        L["bot"] = max(L["bot"], y + h)
    return sorted(lines.values(), key=lambda L: L["top"])


def crop(p, pattern, extra=0):
    img = render(p)
    ls = lines_tsv(img)
    out = []
    for i, L in enumerate(ls):
        if re.search(pattern, " ".join(L["text"])):
            a, b = max(0, i - extra), min(len(ls) - 1, i + extra)
            top, bot = ls[a]["top"] - 8, ls[b]["bot"] + 8
            out.append(img.crop((0, max(0, top), img.size[0], min(img.size[1], bot))))
    return out


if __name__ == "__main__":
    dst = sys.argv[1]
    pieces = []
    for spec in sys.argv[2:]:
        parts = spec.split(":")
        p, pat = int(parts[0]), parts[1]
        extra = int(parts[2]) if len(parts) > 2 else 0
        got = crop(p, pat, extra)
        if not got:
            print(f"nada encontrado: {spec}")
        pieces += got
    if pieces:
        W = max(x.size[0] for x in pieces)
        H = sum(x.size[1] for x in pieces)
        canvas = Image.new("L", (W, H), 255)
        y = 0
        for x in pieces:
            canvas.paste(x, (0, y))
            y += x.size[1]
        if W > 1100:
            canvas = canvas.resize((1100, int(H * 1100 / W)))
        canvas.save(dst)
        print(f"{len(pieces)} recortes -> {dst}")
