"""Logo da All Nails Studio em vetor, redesenhado do arquivo original do Linktree
("logo-variaoes-cores-84.jpeg", 600 px) com potrace; "STUDIO", "EST." e "2020" em curvas
(Montserrat 600/500, a letra mais parecida); monograma redesenhado do destaque do Instagram.
Sem rebrand: mesmas formas, só organizadas em versões."""
import json, pathlib
D = json.loads((pathlib.Path(__file__).resolve().parent / "logo-paths.json").read_text())
CACAU = "#2B211B"


def _grupo(cor):
    w = D["word_off"]
    return (f'<g style="fill:{cor}" fill-rule="evenodd">'
            f'<path transform="translate({w[0]} {w[1]})" d="{D["word"]}"/>'
            f'<path transform="translate(215.5 348.5)" d="{D["studio"]}"/>'
            f'<path transform="translate(212 402)" d="{D["est"]}"/>'
            f'<path transform="translate({390 - D["wano"]:.1f} 402)" d="{D["ano"]}"/>'
            f'<path transform="translate(256.8 357.5) scale(.535)" d="{D["mono_hl"]}"/></g>')


def logo(cor=CACAU, extra=""):
    """versão oficial empilhada: all nails / STUDIO / EST. monograma 2020"""
    return f'<svg viewBox="88 168 424 266" role="img" aria-label="All Nails Studio, est. 2020"{extra}>{_grupo(cor)}</svg>'


def palavra(cor=CACAU, extra=""):
    """só o "all nails", para o topo e os lugares pequenos"""
    w = D["word_off"]
    return (f'<svg viewBox="92 172 416 123" role="img" aria-label="All Nails Studio"{extra}><path style="fill:{cor}" fill-rule="evenodd" '
            f'transform="translate({w[0]} {w[1]})" d="{D["word"]}"/></svg>')


def monograma(cor=CACAU, extra="", rotulo=False):
    """o "an" girado: selo, favicon, enfeite"""
    a = ' role="img" aria-label="All Nails Studio"' if rotulo else ' aria-hidden="true"'
    return f'<svg viewBox="16 15 118 120"{a}{extra}><path style="fill:{cor}" fill-rule="evenodd" d="{D["mono_hl"]}"/></svg>'


def sprite():
    """formas uma vez só no HTML (o resto usa <use>); os <path> não têm cor própria"""
    w = D["word_off"]
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
            f'<path id="ans-word" fill-rule="evenodd" transform="translate({w[0]} {w[1]})" d="{D["word"]}"/>'
            f'<path id="ans-mono" fill-rule="evenodd" d="{D["mono_hl"]}"/></defs></svg>')


def palavra_use(cor, rotulo="All Nails Studio"):
    return f'<svg viewBox="92 172 416 123" role="img" aria-label="{rotulo}"><use href="#ans-word" style="fill:{cor}"/></svg>'


def mono_use(cor):
    return f'<svg viewBox="16 15 118 120" aria-hidden="true"><use href="#ans-mono" style="fill:{cor}"/></svg>'
