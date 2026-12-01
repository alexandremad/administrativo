from django.db import models


def c(n):
    return models.CharField(max_length=n, blank=True)


class Autorizacao(models.Model):
    regiao = c(100)
    nome = c(200)
    estado_civil = c(30)
    data_nasc = models.DateField(null=True, blank=True)
    igreja_nome = c(200)
    igreja_totvs = c(30)
    igreja_endereco = c(250)
    estadual_nome = c(200)
    estadual_totvs = c(30)
    cidade = c(100)
    estado = c(60)
    dia_batismo = models.DateField(null=True, blank=True)
    dirigente_estadual = c(250)  # nome completo e telefone
    dirigente_igreja = c(250)    # nome completo e telefone
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]
        verbose_name = "autorização de batismo"
        verbose_name_plural = "autorizações de batismo"

    def __str__(self):
        return self.nome or f"Autorização #{self.pk}"
