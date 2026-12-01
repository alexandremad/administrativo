from django.db import models

from .defaults import CLAUSULAS_PADRAO, FIADORES_TEXTO_PADRAO, LOCATARIA_PADRAO

TIPO_IGREJA = [("anexo", "Anexo"), ("sucursal", "Sucursal"), ("setorial", "Setorial")]
TIPO_IGREJA_CONTRATO = [("estadual", "Estadual"), ("setorial", "Setorial"), ("central", "Central"),
                        ("regional", "Regional"), ("local", "Local"), ("casa_oracao", "Casa de Oração")]
SIM_NAO = [("", "---"), ("sim", "Sim"), ("nao", "Não")]
UF = "UF"


class Solicitacao(models.Model):
    """Formulário 'SOLICITAÇÃO DE MUDANÇA DE SALÃO' + procedimento (Salão Atual / Pretendido)."""
    # Cabeçalho
    tipo_igreja = models.CharField("Esta igreja é", max_length=15, choices=[("", "---")] + TIPO_IGREJA_CONTRATO, blank=True)
    solicitante = models.CharField("Solicitante", max_length=150, blank=True)
    funcao = models.CharField("Função", max_length=100, blank=True)
    telefones = models.CharField("Telefones", max_length=120, blank=True)
    email = models.CharField("E-mail", max_length=150, blank=True)
    pertence_sucursal = models.CharField("Pertence a Sucursal de", max_length=150, blank=True)
    pertence_setorial = models.CharField("Pertence a Setorial de", max_length=150, blank=True)
    # Salão atual
    tempo_no_imovel = models.CharField("Quanto tempo a IPDA está neste imóvel", max_length=100, blank=True)
    cidade = models.CharField("Cidade", max_length=100, blank=True)
    uf = models.CharField("UF", max_length=2, blank=True)
    rua = models.CharField("Rua", max_length=200, blank=True)
    numero = models.CharField("Nº", max_length=20, blank=True)
    bairro = models.CharField("Bairro", max_length=100, blank=True)
    cep = models.CharField("CEP", max_length=10, blank=True)
    # Motivo
    motivo = models.TextField("Motivo da mudança", blank=True)
    # Dados gerais
    qtd_membros = models.CharField("Quantidade de membros", max_length=50, blank=True)
    valor_aluguel_atual = models.CharField("Valor do aluguel do salão atual", max_length=50, blank=True)
    tamanho_m2 = models.CharField("Tamanho do salão em M²", max_length=50, blank=True)
    qtd_banheiros = models.CharField("Quantos banheiros", max_length=30, blank=True)
    qtd_salas = models.CharField("Quantas salas", max_length=30, blank=True)
    reclamacao_vizinhos = models.CharField("Reclamação de vizinhos", max_length=200, blank=True)
    imovel_conservado = models.CharField("Imóvel conservado", max_length=200, blank=True)
    normas_bombeiro = models.CharField("Normas do corpo de bombeiro", max_length=200, blank=True)
    localizacao = models.CharField("Localização boa ou ruim", max_length=200, blank=True)
    endereco_ipda_proxima = models.TextField("Endereço COMPLETO da IPDA mais próxima", blank=True)
    # Em caso de entrega do imóvel
    precisa_pintura = models.CharField("Precisará fazer a pintura do salão?", max_length=200, blank=True)
    fechaduras = models.CharField("Como estão as fechaduras das portas?", max_length=200, blank=True)
    itens_banheiros = models.CharField("Como estão os itens dos banheiros?", max_length=200, blank=True)
    vidros = models.CharField("Como estão os vidros das janelas ou vitrôs?", max_length=200, blank=True)
    azulejos_pisos = models.CharField("Como estão os azulejos e pisos do salão?", max_length=200, blank=True)
    altar_material = models.CharField("O altar é de madeira ou de alvenaria?", max_length=100, blank=True)
    livraria_material = models.CharField("A livraria é de madeira ou alvenaria?", max_length=100, blank=True)
    reparos_necessarios = models.TextField(
        "No geral, o que será necessário reparar no imóvel para entregar ao proprietário?", blank=True)
    outras_observacoes = models.TextField("Outras observações", blank=True)
    # Procedimento 1 - Salão atual: reparos e reformas
    alteracao_imovel = models.TextField(
        "Houve alguma alteração no imóvel (Ex.: instalação de cômodos (alvenaria); quebra de paredes etc.)?",
        blank=True)
    estimativa_gastos = models.TextField(
        "Estimativa de gastos para entrega do salão (ex.: retirada de altar; ventiladores; livrarias etc.)",
        blank=True)
    # Checklist "Anexar junto à solicitação"
    anexo_contrato = models.BooleanField("Cópia do último contrato", default=False)
    anexo_relatorios = models.BooleanField("Cópia dos 3 últimos relatórios financeiros", default=False)
    anexo_fotos = models.BooleanField("Fotos do salão atual e pretendido", default=False)
    anexo_certidao = models.BooleanField("Certidão Negativa de Débitos (água e energia) do salão pretendido", default=False)
    anexo_ata = models.BooleanField("Ata de concordância dos membros", default=False)
    anexo_docs_imovel = models.BooleanField("Documentações do imóvel (matrícula, escritura, planta, habite-se, espelho IPTU)", default=False)
    anexo_individualizado = models.BooleanField("Hidrômetro e relógio de energia individualizados", default=False)
    anexo_declaracao_reparo = models.BooleanField("Declaração sobre reparo no imóvel atual", default=False)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-atualizado_em"]
        verbose_name = "Solicitação de mudança de salão"
        verbose_name_plural = "Solicitações de mudança de salão"

    def __str__(self):
        return f"{self.solicitante or 'Sem solicitante'} – {self.bairro or self.cidade or 'sem endereço'}"


class Declaracao(models.Model):
    """Declaração sobre a situação estrutural do imóvel (atual) – duas variantes."""
    TIPOS = [("perfeito", "Em perfeito estado (sem reparos)"), ("reparos", "Necessita de reparos")]
    solicitacao = models.ForeignKey(Solicitacao, null=True, blank=True, on_delete=models.SET_NULL,
                                    related_name="declaracoes", verbose_name="Solicitação")
    tipo = models.CharField("Tipo de declaração", max_length=10, choices=TIPOS, default="perfeito")
    proprietario = models.CharField("Eu (nome do proprietário)", max_length=150, blank=True)
    cpf = models.CharField("CPF nº", max_length=20, blank=True)
    residente = models.CharField("Residente à", max_length=250, blank=True)
    imovel = models.CharField("Proprietário do imóvel situado a", max_length=300, blank=True)
    texto_perfeito = models.TextField(
        "Texto (perfeito estado)", blank=True,
        default="informo a quem interessar que o imóvel encontra-se em perfeito estado de conservação, "
                "não necessitando de reparos referente a manutenção.")
    texto_reparos = models.TextField(
        "Texto (necessita reparos)", blank=True,
        default="informo a quem interessar que o imóvel necessita de alguns reparos referentes à conservação, "
                "sendo necessários os seguintes reparos:")
    reparo1 = models.CharField("1.", max_length=250, blank=True)
    reparo2 = models.CharField("2.", max_length=250, blank=True)
    reparo3 = models.CharField("3.", max_length=250, blank=True)
    reparo4 = models.CharField("4.", max_length=250, blank=True)
    reparo5 = models.CharField("5.", max_length=250, blank=True)
    reparo6 = models.CharField("6.", max_length=250, blank=True)
    locador_assinatura = models.CharField("LOCADOR", max_length=150, blank=True)
    locador_cpf = models.CharField("CPF (assinatura)", max_length=20, blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-atualizado_em"]
        verbose_name = "Declaração estrutural do imóvel"
        verbose_name_plural = "Declarações estruturais do imóvel"

    def __str__(self):
        return f"Declaração – {self.proprietario or 'sem nome'}"

    @property
    def reparos(self):
        return [getattr(self, f"reparo{i}") for i in range(1, 7)]


class FichaSalao(models.Model):
    """Ficha do salão pretendido (Procedimento 2)."""
    solicitacao = models.ForeignKey(Solicitacao, null=True, blank=True, on_delete=models.SET_NULL,
                                    related_name="fichas", verbose_name="Solicitação")
    # Locador
    nome = models.CharField("Nome", max_length=150, blank=True)
    endereco = models.CharField("Endereço", max_length=200, blank=True)
    numero = models.CharField("nº", max_length=20, blank=True)
    bairro = models.CharField("Bairro", max_length=100, blank=True)
    cidade = models.CharField("Cidade", max_length=100, blank=True)
    uf = models.CharField("UF", max_length=2, blank=True)
    rg = models.CharField("RG", max_length=30, blank=True)
    cpf = models.CharField("CPF", max_length=20, blank=True)
    data_nascimento = models.DateField("Data de nascimento", null=True, blank=True)
    estado_civil = models.CharField("Estado civil", max_length=40, blank=True)
    contatos = models.CharField("Contatos", max_length=150, blank=True)
    email = models.CharField("E-mail", max_length=150, blank=True)
    banco = models.CharField("Banco", max_length=80, blank=True)
    tipo_conta = models.CharField("Tipo de conta", max_length=10, blank=True,
                                  choices=[("", "---"), ("corrente", "Conta Corrente"), ("poupanca", "Conta Poupança")])
    conta_numero = models.CharField("Nº da conta", max_length=30, blank=True)
    agencia = models.CharField("Agência", max_length=20, blank=True)
    operacao = models.CharField("Operação", max_length=20, blank=True)
    # Imóvel (segundo bloco Nome/Endereço do modelo)
    imovel_nome = models.CharField("Nome", max_length=150, blank=True)
    imovel_endereco = models.CharField("Endereço", max_length=200, blank=True)
    imovel_numero = models.CharField("nº", max_length=20, blank=True)
    imovel_bairro = models.CharField("Bairro", max_length=100, blank=True)
    imovel_cidade = models.CharField("Cidade", max_length=100, blank=True)
    imovel_uf = models.CharField("UF", max_length=2, blank=True)
    # Locação
    total_meses = models.CharField("Total de meses", max_length=10, blank=True)
    inicio = models.DateField("Início", null=True, blank=True)
    fim = models.DateField("Fim", null=True, blank=True)
    valor_aluguel = models.DecimalField("Valor do aluguel (R$)", max_digits=10, decimal_places=2, null=True, blank=True)
    forma_pagamento = models.CharField("Forma de pagamento", max_length=10, blank=True,
                                       choices=[("", "---"), ("vencido", "Vencido"), ("adiantado", "Adiantado")])
    tamanho_m2 = models.CharField("Tamanho do imóvel em m²", max_length=30, blank=True)
    qtd_banheiros = models.CharField("Nº de banheiros", max_length=20, blank=True)
    qtd_salas = models.CharField("Nº de salas", max_length=20, blank=True)
    estacionamento = models.CharField("Estacionamento", max_length=3, blank=True, choices=SIM_NAO)
    vagas = models.CharField("Nº de vagas", max_length=10, blank=True)
    # Garantia
    garantia_fiador = models.BooleanField("Fiador", default=False)
    fiador_nome = models.CharField("Nome do fiador", max_length=150, blank=True)
    fiador_rg = models.CharField("RG do fiador", max_length=30, blank=True)
    fiador_cpf = models.CharField("CPF do fiador", max_length=20, blank=True)
    garantia_caucao = models.BooleanField("Depósito caução", default=False)
    caucao_quantos = models.CharField("Quantos?", max_length=30, blank=True)
    garantia_nenhuma = models.BooleanField("Nenhuma", default=False)
    # Avaliação
    distancia_salao_atual = models.CharField("Distância do salão atual", max_length=100, blank=True)
    quem_paga_iptu = models.CharField("Quem pagará o IPTU?", max_length=100, blank=True)
    ventilacao = models.CharField("Há ventilação no imóvel?", max_length=100, blank=True)
    localizacao = models.CharField("Localização boa ou ruim?", max_length=100, blank=True)
    area = models.CharField("Área comercial ou residencial?", max_length=100, blank=True)
    conservado = models.CharField("Imóvel conservado?", max_length=100, blank=True)
    bombeiro_rampa = models.BooleanField("Rampa", default=False)
    bombeiro_banheiro_def = models.BooleanField("Banheiro para deficientes", default=False)
    bombeiro_extintores = models.BooleanField("Extintores", default=False)
    bombeiro_outros = models.CharField("Outros", max_length=200, blank=True)
    doc_planta = models.BooleanField("Planta aprovada", default=False)
    doc_habitese = models.BooleanField("HABITE-SE", default=False)
    doc_escritura = models.BooleanField("Escritura", default=False)
    doc_avcb = models.BooleanField("AVCB", default=False)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-atualizado_em"]
        verbose_name = "Ficha do salão pretendido"
        verbose_name_plural = "Fichas do salão pretendido"

    def __str__(self):
        return f"Ficha – {self.imovel_endereco or self.nome or 'sem endereço'}"


class Contrato(models.Model):
    """Contrato de locação não residencial."""
    solicitacao = models.ForeignKey(Solicitacao, null=True, blank=True, on_delete=models.SET_NULL,
                                    related_name="contratos", verbose_name="Solicitação")
    # Cabeçalho
    dirigente = models.CharField("Nome do dirigente ou financeira", max_length=150, blank=True)
    telefone_dirigente = models.CharField("Tel.", max_length=40, blank=True)
    totvs = models.CharField("TOTVS (etiqueta)", max_length=20, blank=True)
    tipo_igreja = models.CharField("Esta IPDA é", max_length=15, choices=[("", "---")] + TIPO_IGREJA_CONTRATO, blank=True)
    pertence_sucursal = models.CharField("(Se Anexo) Pertence à Sucursal de", max_length=150, blank=True)
    # I) Locador
    locador_nome = models.CharField("Nome", max_length=150, blank=True)
    locador_endereco = models.CharField("Endereço", max_length=200, blank=True)
    locador_numero = models.CharField("Nº", max_length=20, blank=True)
    locador_bairro = models.CharField("Bairro", max_length=100, blank=True)
    locador_cidade = models.CharField("Cidade", max_length=100, blank=True)
    locador_uf = models.CharField("UF", max_length=2, blank=True)
    locador_complemento = models.CharField("Complemento", max_length=100, blank=True)
    locador_telefone = models.CharField("Telefone", max_length=40, blank=True)
    locador_cep = models.CharField("CEP", max_length=10, blank=True)
    locador_estado_civil = models.CharField("Estado civil", max_length=40, blank=True)
    locador_cpf_cnpj = models.CharField("CPF/CNPJ", max_length=25, blank=True)
    locador_rg = models.CharField("RG", max_length=30, blank=True)
    # II) Locatária
    locataria = models.TextField("Locatária", default=LOCATARIA_PADRAO)
    # III) Imóvel
    imovel_endereco = models.CharField("Endereço", max_length=200, blank=True)
    imovel_numero = models.CharField("Nº", max_length=20, blank=True)
    imovel_bairro = models.CharField("Bairro", max_length=100, blank=True)
    imovel_cidade = models.CharField("Cidade", max_length=100, blank=True)
    imovel_uf = models.CharField("UF", max_length=2, blank=True)
    finalidade = models.CharField("Finalidade da locação", max_length=200,
                                  default="CULTOS RELIGIOSOS DE ADORAÇÃO A DEUS.")
    # IV) Valor
    valor = models.DecimalField("Valor mensal (R$)", max_digits=10, decimal_places=2, null=True, blank=True)
    valor_extenso = models.CharField("Valor por extenso", max_length=200, blank=True)
    dia_pagamento = models.CharField("Dia do pagamento (ex.: 10 (dez))", max_length=40, blank=True)
    # V) Prazo
    total_meses = models.CharField("Total de meses (ex.: 30 (trinta))", max_length=40, blank=True)
    inicio = models.DateField("Início", null=True, blank=True)
    termino = models.DateField("Término", null=True, blank=True)
    # VI a XV (editável)
    clausulas = models.TextField("Cláusulas VI a XV", default=CLAUSULAS_PADRAO)
    # XVI) Fiadores
    fiador1_nome = models.CharField("Fiador 1 – Nome", max_length=150, blank=True)
    fiador1_rg = models.CharField("Fiador 1 – RG", max_length=30, blank=True)
    fiador1_cpf = models.CharField("Fiador 1 – CPF", max_length=20, blank=True)
    fiador2_nome = models.CharField("Fiador 2 – Nome", max_length=150, blank=True)
    fiador2_rg = models.CharField("Fiador 2 – RG", max_length=30, blank=True)
    fiador2_cpf = models.CharField("Fiador 2 – CPF", max_length=20, blank=True)
    texto_fiadores = models.TextField("Texto da fiança", default=FIADORES_TEXTO_PADRAO)
    # Assinaturas
    cidade_assinatura = models.CharField("Cidade de", max_length=100, blank=True)
    dia_assinatura = models.CharField("Dia", max_length=4, blank=True)
    mes_assinatura = models.CharField("Mês", max_length=20, blank=True)
    ano_assinatura = models.CharField("Ano (20..)", max_length=4, blank=True)
    testemunha1 = models.CharField("Testemunha 1", max_length=150, blank=True)
    testemunha2 = models.CharField("Testemunha 2", max_length=150, blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-atualizado_em"]
        verbose_name = "Contrato de locação não residencial"
        verbose_name_plural = "Contratos de locação não residencial"

    def __str__(self):
        return f"Contrato – {self.locador_nome or 'sem locador'}"
