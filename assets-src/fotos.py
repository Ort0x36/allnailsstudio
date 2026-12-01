"""Prepara as fotos do site (rodar uma vez, dentro de site/): python3 assets-src/fotos.py
Origem: portfólio e fotos do estúdio publicados pela All Nails no Fresha (docs/fresha-fotos, baixadas em
30/11/2026 com f_width=1920) e um post do Instagram (docs/ig/05-hd.jpg). Nenhuma foto com criança."""
import pathlib
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent; SITE = HERE.parent; DOCS = SITE.parent / "docs"
OUT = SITE / "img"; OUT.mkdir(exist_ok=True)
F = DOCS / "fresha-fotos"
LISTA = {
 "set-black-chrome": ("p-a9a621bd.jpg", None, 1100),
 "set-red-almond": ("p-173b3d22.jpg", None, 1000),
 "set-nude-art": ("p-1b7f2f21.jpg", None, 1000),
 "set-animal": ("p-3ba68bde.jpg", None, 1000),
 "set-silver": ("p-45bd1ccd.jpg", None, 1000),
 "set-nude-lines": ("p-57b60d0b.jpg", None, 1000),
 "set-red-short": ("p-8ca775ee.jpg", None, 1000),
 "set-cat-eye": ("p-ca452d3c.jpg", None, 1000),
 "set-red-round": ("p-fcd6167f.jpg", None, 1000),
 "studio-arch": ("v-819251f2.jpg", None, 1400),
 "studio-wall": ("v-406267b7.jpg", (0, 0, 1536, 640), 1400),
 "studio-evening": ("v-a7a9324c.jpg", None, 1400),
 "studio-card": ("v-8fd4cddf.jpg", None, 1200),
 "cows-lane-sign": ("v-d32915cd.jpg", None, 1400),
}
for nome, (arq, crop, larg) in LISTA.items():
    im = Image.open(F / arq).convert("RGB")
    if crop: im = im.crop(crop)
    if im.width > larg: im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
    im.save(OUT / f"{nome}.jpg", quality=84, optimize=True, progressive=True)
    print(nome, im.size)
im = Image.open(DOCS / "ig" / "05-hd.jpg").convert("RGB")
im = im.crop((0, 120, 1206, 1608)).resize((900, round(1488 * 900 / 1206)), Image.LANCZOS)
im.save(OUT / "set-xmas-blue.jpg", quality=84, optimize=True, progressive=True); print("set-xmas-blue", im.size)
