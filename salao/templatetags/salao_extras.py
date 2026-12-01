import re

from django import template
from django.utils.html import escape
from django.utils.safestring import mark_safe

register = template.Library()


def _md(s):
    """Escapa o texto e converte **negrito**."""
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", str(escape(s)), flags=re.S)


@register.filter
def md(texto):
    """Texto simples com **negrito**; quebra de linha vira <br>."""
    return mark_safe(_md(texto or "").replace("\n", "<br>"))


@register.filter
def clausulas(texto):
    """Cada '## Título' abre um bloco com borda e título sublinhado (como no modelo físico);
    parágrafos separados por linha em branco; **negrito** suportado."""
    blocos, atual = [], None
    for bloco in (texto or "").replace("\r\n", "\n").split("\n\n"):
        bloco = bloco.strip()
        if not bloco:
            continue
        linhas = bloco.split("\n")
        if linhas[0].startswith("## "):
            if atual:
                blocos.append(atual)
            atual = {"titulo": linhas[0][3:], "ps": []}
            linhas = linhas[1:]
        elif atual is None:
            atual = {"titulo": "", "ps": []}
        if linhas:
            atual["ps"].append("<br>".join(_md(l) for l in linhas))
    if atual:
        blocos.append(atual)
    out = []
    for b in blocos:
        h = f'<div class="h">{escape(b["titulo"])}</div>' if b["titulo"] else ""
        corpo = "".join(f"<p>{p}</p>" for p in b["ps"])
        out.append(f'<div class="blk">{h}<div class="b">{corpo}</div></div>')
    return mark_safe("\n".join(out))


@register.filter
def paragrafos(texto):
    return mark_safe("".join(f"<p>{_md(p.strip()).replace(chr(10), '<br>')}</p>"
                             for p in (texto or "").replace("\r\n", "\n").split("\n\n") if p.strip()))


@register.filter
def data_br(d):
    return d.strftime("%d/%m/%Y") if d else ""


@register.filter
def marca(v):
    """Caixa de marcação como no modelo físico."""
    return mark_safe("(&nbsp;X&nbsp;)" if v else "(&nbsp;&nbsp;&nbsp;)")


@register.filter
def igual(a, b):
    return mark_safe("(&nbsp;X&nbsp;)" if a == b else "(&nbsp;&nbsp;&nbsp;)")


@register.filter
def caixa(a, b):
    """☒ / ☐ como no cabeçalho do contrato."""
    return mark_safe("☒" if a == b else "☐")


@register.filter
def dinheiro(v):
    if v is None or v == "":
        return ""
    return f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
