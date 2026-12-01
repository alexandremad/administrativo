from django.contrib import admin

from .models import Autorizacao


@admin.register(Autorizacao)
class AutorizacaoAdmin(admin.ModelAdmin):
    list_display = ("nome", "igreja_nome", "cidade", "estado", "dia_batismo")
    search_fields = ("nome", "igreja_nome", "estadual_nome")
