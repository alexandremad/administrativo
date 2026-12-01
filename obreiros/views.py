from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import FilhoFormSet, GestaoFormSet, ObreiroForm
from .models import Obreiro


def lista(request):
    q = request.GET.get("q", "").strip()
    obreiros = Obreiro.objects.all()
    if q:
        obreiros = obreiros.filter(nome__icontains=q)
    return render(request, "obreiros/lista.html", {"obreiros": obreiros, "q": q})


def ficha(request, pk=None):
    obj = get_object_or_404(Obreiro, pk=pk) if pk else None
    post = request.method == "POST"
    form = ObreiroForm(request.POST if post else None, request.FILES if post else None, instance=obj)
    filhos = FilhoFormSet(request.POST if post else None, instance=obj, prefix="filhos")
    gestoes = GestaoFormSet(request.POST if post else None, instance=obj, prefix="gestoes")
    if post and form.is_valid() and filhos.is_valid() and gestoes.is_valid():
        obj = form.save()
        filhos.instance = obj
        filhos.save()
        gestoes.instance = obj
        gestoes.save()
        messages.success(request, "Ficha salva.")
        return redirect("obreiros:editar", pk=obj.pk)
    return render(request, "obreiros/ficha.html",
                  {"form": form, "filhos": filhos, "gestoes": gestoes, "obj": obj})


def excluir(request, pk):
    obj = get_object_or_404(Obreiro, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Ficha excluída.")
    return redirect("obreiros:lista")
