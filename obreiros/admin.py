from django.contrib import admin

from .models import Filho, IPDADirigida, Obreiro


class FilhoInline(admin.TabularInline):
    model = Filho
    extra = 0


class GestaoInline(admin.TabularInline):
    model = IPDADirigida
    extra = 0


@admin.register(Obreiro)
class ObreiroAdmin(admin.ModelAdmin):
    list_display = ("nome", "cidade", "uf", "funcao", "fone")
    search_fields = ("nome", "cpf", "rg")
    inlines = [FilhoInline, GestaoInline]
