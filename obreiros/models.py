from django.db import models

FUNCAO = [
    ("vol_financeiro", "VOL. FINANCEIRO(A)"), ("cooperador", "COOPERADOR(A)"),
    ("diacono", "DIÁCONO"), ("presbitero", "PRESBÍTERO"), ("evangelista", "EVANGELISTA"),
]
CARGO_TERMO = [
    ("obreiro", "OBREIRO(A) RELIGIOSO(A)"), ("cooperador", "COOPERADOR(A)"),
    ("vol_financeiro", "VOLUNTÁRIO(A) FINANCEIRO(A)"), ("voluntario", "VOLUNTÁRIO(A)"),
    ("recepcionista", "RECEPCIONISTA"), ("diacono", "DIÁCONO"),
    ("ministro_culto", "MINISTRO DE CULTO"), ("presbitero", "PRESBÍTERO"), ("pastor", "PASTOR"),
]
CARGO_COMPROMISSO = [
    ("vol_financeiro", "Voluntário(a) Financeiro(a)"), ("cooperador", "Cooperador(a)"),
    ("diacono", "Diácono"), ("presbitero", "Presbítero"), ("dirigente", "Dirigente"),
    ("conselheiro", "Conselheiro(a) Espiritual"),
]


def c(n, **kw):
    return models.CharField(max_length=n, blank=True, **kw)


class Obreiro(models.Model):
    # --- Dados pessoais
    foto = models.ImageField(upload_to="fotos/", blank=True)
    nome = c(200)
    endereco = c(200); numero = c(20); complemento = c(100)
    bairro = c(100); cidade = c(100); uf = c(2)
    rg = c(30); cpf = c(20); passaporte = c(30)
    cidade_nasc = c(100); uf_nasc = c(2); data_nasc = c(20)
    estado_civil = c(30); data_casamento = c(20)
    fone = c(30); email = models.EmailField(blank=True)
    nome_pai = c(200); nome_mae = c(200)
    profissao = c(100); ocupacao_atual = c(200)
    # --- Dados familiares
    tem_filhos = models.BooleanField(null=True, blank=True)
    num_dependentes = c(3)
    conjuge_nome = c(200); conjuge_data_nasc = c(20)
    conjuge_crente = models.BooleanField(null=True, blank=True)
    conjuge_ministerio = c(100)
    # --- Dados ministeriais
    denominacao_conversao = c(200)
    data_conversao = c(20); data_batismo = c(20)
    funcao = c(20, choices=FUNCAO)
    ord_cooperador = c(20); ord_diacono = c(20); ord_presbitero = c(20)
    ord_vol_financeiro = c(20); ord_evangelista = c(20)
    possui_credencial = models.BooleanField(null=True, blank=True)
    recebe_prebenda = models.BooleanField(null=True, blank=True)
    prebenda_tempo = c(30); prebenda_desde = c(20)
    dirige_ipda = models.BooleanField(null=True, blank=True)
    dirige_qual = c(200)
    cong_endereco = c(200); cong_bairro = c(100); cong_cidade = c(100); cong_uf = c(2)
    cong_cep = c(12); cong_dirigente = c(200); cong_ddd = c(4); cong_tel = c(20)
    sede_setorial = c(100); sucursal = c(100)
    # --- Continuação
    dirigiu_exterior = models.BooleanField(null=True, blank=True)
    exterior_cidades = c(300); exterior_paises = c(300)
    doenca_exterior = models.BooleanField(null=True, blank=True)
    doenca_quem = c(100); doenca_quais = c(200)
    motivo_volta = models.TextField(blank=True)
    fala_idioma = models.BooleanField(null=True, blank=True)
    idiomas = c(200); escolaridade = c(100)
    melhor_ipda = models.TextField(blank=True)
    disciplinado = models.BooleanField(null=True, blank=True)
    disciplinado_vezes = c(5)
    disciplina_motivo = models.TextField(blank=True)
    curso_ministerial = models.BooleanField(null=True, blank=True)
    curso_qual = c(200)
    obs = models.TextField(blank=True)
    # --- Termo de adesão
    nacionalidade = c(60); data_congregar = c(20)
    termo_cidade = c(100); termo_estado = c(2)
    termo_prebenda = models.BooleanField(null=True, blank=True)
    termo_prebenda_inicio = c(20)
    termo_cargo = c(20, choices=CARGO_TERMO)
    ultimo_endereco = c(200); pais = c(60)
    # --- Compromisso religioso
    comp_cargo = c(20, choices=CARGO_COMPROMISSO)
    comp_rua = c(200); comp_numero = c(20); comp_bairro = c(100)
    comp_cidade = c(100); comp_antiga_sede = c(100)

    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "obreiro(a)"
        verbose_name_plural = "obreiros(as)"

    def __str__(self):
        return self.nome or f"Obreiro #{self.pk}"


class Filho(models.Model):
    obreiro = models.ForeignKey(Obreiro, on_delete=models.CASCADE, related_name="filhos")
    nome = c(200)
    data_nasc = c(20)


class IPDADirigida(models.Model):
    obreiro = models.ForeignKey(Obreiro, on_delete=models.CASCADE, related_name="gestoes")
    ano = c(4); ipda = c(150); uf = c(2); tempo = c(50)

    class Meta:
        verbose_name = "IPDA dirigida"
        verbose_name_plural = "IPDAs dirigidas"
