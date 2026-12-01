from django import forms

from .models import Contrato, Declaracao, FichaSalao, Solicitacao

DATA = forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"})


class BaseForm(forms.ModelForm):
    # Seções (título, [campos]) usadas para montar a tela de edição na mesma ordem do modelo físico.
    secoes = []

    def get_secoes(self):
        return [(t, [self[n] for n in nomes]) for t, nomes in self.secoes]


class SolicitacaoForm(BaseForm):
    secoes = [
        ("Identificação", ["tipo_igreja", "solicitante", "funcao", "telefones", "email",
                           "pertence_sucursal", "pertence_setorial"]),
        ("Salão atual", ["tempo_no_imovel", "cidade", "uf", "rua", "numero", "bairro", "cep"]),
        ("Motivo da mudança", ["motivo"]),
        ("Dados gerais", ["qtd_membros", "valor_aluguel_atual", "tamanho_m2", "qtd_banheiros", "qtd_salas",
                          "reclamacao_vizinhos", "imovel_conservado", "normas_bombeiro", "localizacao",
                          "endereco_ipda_proxima"]),
        ("Em caso da entrega do imóvel", ["precisa_pintura", "fechaduras", "itens_banheiros", "vidros",
                                           "azulejos_pisos", "altar_material", "livraria_material",
                                           "reparos_necessarios"]),
        ("Reparos e reformas para entregar o imóvel", ["alteracao_imovel", "estimativa_gastos"]),
        ("Outras observações", ["outras_observacoes"]),
        ("Anexar junto à solicitação (checklist)", ["anexo_contrato", "anexo_relatorios", "anexo_fotos",
                                                    "anexo_certidao", "anexo_ata", "anexo_docs_imovel",
                                                    "anexo_individualizado", "anexo_declaracao_reparo"]),
    ]

    class Meta:
        model = Solicitacao
        exclude = ["criado_em", "atualizado_em"]
        widgets = {k: forms.Textarea(attrs={"rows": 3}) for k in
                   ["motivo", "endereco_ipda_proxima", "reparos_necessarios", "outras_observacoes",
                    "alteracao_imovel", "estimativa_gastos"]}


class DeclaracaoForm(BaseForm):
    secoes = [
        ("Declaração", ["solicitacao", "tipo", "proprietario", "cpf", "residente", "imovel"]),
        ("Texto da declaração (editável)", ["texto_perfeito", "texto_reparos"]),
        ("Reparos necessários (apenas modelo 'Necessita de reparos')",
         ["reparo1", "reparo2", "reparo3", "reparo4", "reparo5", "reparo6"]),
        ("Assinatura", ["locador_assinatura", "locador_cpf"]),
    ]

    class Meta:
        model = Declaracao
        exclude = ["criado_em", "atualizado_em"]
        widgets = {"texto_perfeito": forms.Textarea(attrs={"rows": 3}),
                   "texto_reparos": forms.Textarea(attrs={"rows": 3})}


class FichaForm(BaseForm):
    secoes = [
        ("Vínculo", ["solicitacao"]),
        ("Locador", ["nome", "endereco", "numero", "bairro", "cidade", "uf", "rg", "cpf", "data_nascimento",
                     "estado_civil", "contatos", "email"]),
        ("Dados bancários", ["banco", "tipo_conta", "conta_numero", "agencia", "operacao"]),
        ("Imóvel pretendido", ["imovel_nome", "imovel_endereco", "imovel_numero", "imovel_bairro",
                               "imovel_cidade", "imovel_uf"]),
        ("Locação", ["total_meses", "inicio", "fim", "valor_aluguel", "forma_pagamento", "tamanho_m2",
                     "qtd_banheiros", "qtd_salas", "estacionamento", "vagas"]),
        ("Garantia locatícia", ["garantia_fiador", "fiador_nome", "fiador_rg", "fiador_cpf",
                                "garantia_caucao", "caucao_quantos", "garantia_nenhuma"]),
        ("Avaliação do imóvel", ["distancia_salao_atual", "quem_paga_iptu", "ventilacao", "localizacao",
                                 "area", "conservado"]),
        ("Normas do corpo de bombeiro", ["bombeiro_rampa", "bombeiro_banheiro_def", "bombeiro_extintores",
                                         "bombeiro_outros"]),
        ("Documentos do imóvel", ["doc_planta", "doc_habitese", "doc_escritura", "doc_avcb"]),
    ]

    class Meta:
        model = FichaSalao
        exclude = ["criado_em", "atualizado_em"]
        widgets = {"data_nascimento": DATA, "inicio": DATA, "fim": DATA}


class ContratoForm(BaseForm):
    secoes = [
        ("Vínculo e cabeçalho", ["solicitacao", "dirigente", "telefone_dirigente", "totvs", "tipo_igreja",
                                  "pertence_sucursal"]),
        ("I) Locador(a)", ["locador_nome", "locador_endereco", "locador_numero", "locador_bairro",
                           "locador_cidade", "locador_uf", "locador_complemento", "locador_telefone",
                           "locador_cep", "locador_estado_civil", "locador_cpf_cnpj", "locador_rg"]),
        ("II) Locatária", ["locataria"]),
        ("III) Imóvel objeto da locação", ["imovel_endereco", "imovel_numero", "imovel_bairro",
                                           "imovel_cidade", "imovel_uf", "finalidade"]),
        ("IV) Valor mensal da locação", ["valor", "valor_extenso", "dia_pagamento"]),
        ("V) Prazo da locação", ["total_meses", "inicio", "termino"]),
        ("VI a XV) Cláusulas (editável: '## ' no início da linha = título; **texto** = negrito; a linha === QUEBRA DE PÁGINA === separa a folha 1 da folha 2)", ["clausulas"]),
        ("XVI) Fiador(es)", ["fiador1_nome", "fiador1_rg", "fiador1_cpf", "fiador2_nome", "fiador2_rg",
                             "fiador2_cpf", "texto_fiadores"]),
        ("Assinaturas", ["cidade_assinatura", "dia_assinatura", "mes_assinatura", "ano_assinatura",
                         "testemunha1", "testemunha2"]),
    ]

    class Meta:
        model = Contrato
        exclude = ["criado_em", "atualizado_em"]
        widgets = {"inicio": DATA, "termino": DATA,
                   "locataria": forms.Textarea(attrs={"rows": 5}),
                   "clausulas": forms.Textarea(attrs={"rows": 30}),
                   "texto_fiadores": forms.Textarea(attrs={"rows": 8})}
