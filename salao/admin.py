from django.contrib import admin

from .models import Contrato, Declaracao, FichaSalao, Solicitacao

for m in (Solicitacao, Declaracao, FichaSalao, Contrato):
    admin.site.register(m)
