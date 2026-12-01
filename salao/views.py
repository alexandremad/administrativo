from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import ContratoForm, DeclaracaoForm, FichaForm, SolicitacaoForm
from .models import Contrato, Declaracao, FichaSalao, Solicitacao

# slug -> (Model, Form, título plural, template de impressão)
CONFIG = {
    "solicitacoes": (Solicitacao, SolicitacaoForm, "Solicitações de mudança de salão", "salao/print_solicitacao.html"),
    "declaracoes": (Declaracao, DeclaracaoForm, "Declarações estruturais do imóvel", "salao/print_declaracao.html"),
    "fichas": (FichaSalao, FichaForm, "Fichas do salão pretendido", "salao/print_ficha.html"),
    "contratos": (Contrato, ContratoForm, "Contratos de locação", "salao/print_contrato.html"),
}


def dividir_clausulas(texto):
    """Separa as cláusulas entre a folha 1 e a folha 2 do contrato.
    Usa a linha '=== QUEBRA DE PÁGINA ==='; se não existir (contratos antigos),
    quebra antes do item 'B) Receber as chaves', como no modelo físico."""
    from .defaults import QUEBRA_PAGINA
    texto = (texto or "").replace("\r\n", "\n")
    if QUEBRA_PAGINA in texto:
        a, b = texto.split(QUEBRA_PAGINA, 1)
        return a.strip(), b.strip()
    for marca in ("**B)** Receber as chaves", "B) Receber as chaves"):
        i = texto.find(marca)
        if i != -1:
            return texto[:i].strip(), texto[i:].strip()
    return texto.strip(), ""


def _cfg(slug):
    if slug not in CONFIG:
        from django.http import Http404
        raise Http404
    return CONFIG[slug]


def inicio(request):
    blocos = [(slug, titulo, Model.objects.count(), Model.objects.all()[:5])
              for slug, (Model, _f, titulo, _t) in CONFIG.items()]
    return render(request, "salao/inicio.html", {"blocos": blocos})


def lista(request, slug):
    Model, _Form, titulo, _t = _cfg(slug)
    return render(request, "salao/lista.html", {"slug": slug, "titulo": titulo, "objetos": Model.objects.all()})


def editar(request, slug, pk=None):
    Model, Form, titulo, _t = _cfg(slug)
    obj = get_object_or_404(Model, pk=pk) if pk else None
    initial = {}
    if not obj and request.GET.get("solicitacao") and "solicitacao" in Form.base_fields:
        initial["solicitacao"] = request.GET["solicitacao"]
    form = Form(request.POST or None, instance=obj, initial=initial)
    if request.method == "POST" and form.is_valid():
        obj = form.save()
        messages.success(request, "Salvo com sucesso.")
        if "salvar_imprimir" in request.POST:
            return redirect("salao:imprimir", slug=slug, pk=obj.pk)
        if "salvar_continuar" in request.POST:
            return redirect("salao:editar", slug=slug, pk=obj.pk)
        return redirect("salao:lista", slug=slug)
    return render(request, "salao/form.html", {"form": form, "slug": slug, "titulo": titulo, "obj": obj,
                                                "secoes": form.get_secoes()})


def imprimir(request, slug, pk):
    Model, _Form, titulo, template = _cfg(slug)
    obj = get_object_or_404(Model, pk=pk)
    ctx = {"o": obj, "slug": slug}
    if slug == "contratos":
        ctx["c1"], ctx["c2"] = dividir_clausulas(obj.clausulas)
    if slug == "solicitacoes":
        from .defaults import ANEXOS
        ctx["anexos"] = [(getattr(obj, c), t) for c, t in ANEXOS]
    return render(request, template, ctx)


def excluir(request, slug, pk):
    Model, _Form, titulo, _t = _cfg(slug)
    obj = get_object_or_404(Model, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Registro excluído.")
        return redirect("salao:lista", slug=slug)
    return render(request, "salao/excluir.html", {"obj": obj, "slug": slug, "titulo": titulo})


def processo(request, pk):
    """Visão geral de uma solicitação com os documentos vinculados."""
    s = get_object_or_404(Solicitacao, pk=pk)
    return render(request, "salao/processo.html", {"s": s})
