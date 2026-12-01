from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AutorizacaoForm
from .models import Autorizacao


def lista(request):
    q = request.GET.get("q", "").strip()
    itens = Autorizacao.objects.all()
    if q:
        itens = itens.filter(nome__icontains=q)
    return render(request, "batismo/lista.html", {"itens": itens, "q": q})


def autorizacao(request, pk=None):
    obj = get_object_or_404(Autorizacao, pk=pk) if pk else None
    form = AutorizacaoForm(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid():
        obj = form.save()
        messages.success(request, "Autorização salva.")
        return redirect("batismo:editar", pk=obj.pk)
    return render(request, "batismo/autorizacao.html", {"form": form, "obj": obj})


def excluir(request, pk):
    obj = get_object_or_404(Autorizacao, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Autorização excluída.")
    return redirect("batismo:lista")
