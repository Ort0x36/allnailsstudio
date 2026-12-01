"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py"""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE)); from logo import logo, monograma  # noqa: E402
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Hedvig+Letters+Serif:opsz@12..24&family=Reddit+Sans:wght@500;600;700&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#EFE8E1;font-family:'Reddit Sans';color:#2B211B;position:relative}}
.l{{position:absolute;left:70px;top:58px;width:600px}}
.logo svg{{width:330px;height:auto;display:block}}
h1{{font:400 50px/1.08 'Hedvig Letters Serif';margin-top:34px}}
h1 em{{color:#A3262A}} .s{{font-size:23px;color:#5E5049;margin-top:14px;font-weight:500}}
.tags{{display:flex;gap:12px;margin-top:30px;flex-wrap:wrap}}
.tags span{{font-weight:600;font-size:21px;border:2px solid #2B211B;border-radius:99px;padding:9px 18px}}
.tags span.d{{background:#2B211B;color:#EFE8E1}}
.arco{{position:absolute;right:70px;top:50px;width:400px;height:530px;border-radius:999px 999px 26px 26px;overflow:hidden;border:6px solid #E9B872}}
.arco img{{width:100%;height:100%;object-fit:cover}}
.mono{{position:absolute;right:420px;bottom:-60px;width:260px;opacity:.08}}
</style></head><body>
<div class="mono">{monograma('#745842')}</div>
<div class="l"><div class="logo">{logo('#2B211B')}</div>
<h1>Nails that last, now on <em>Cow's Lane</em>.</h1><p class="s">BIAB · gel · extensions · nail art · Temple Bar</p>
<div class="tags"><span class="d">5.0 · 1,506 reviews on Fresha</span><span>Build your set online</span></div></div>
<div class="arco"><img src="{IMG}/set-black-chrome.jpg"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
tmp.unlink()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(acima de 300 KB!)" if kb > 300 else "")
