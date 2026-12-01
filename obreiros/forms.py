from django import forms
from django.forms import inlineformset_factory

from .models import (CARGO_COMPROMISSO, CARGO_TERMO, FUNCAO, Filho, IPDADirigida, Obreiro)

SIM_NAO = [("True", "SIM"), ("False", "NÃO")]
BOOLEANOS = ["tem_filhos", "conjuge_crente", "possui_credencial", "recebe_prebenda",
             "dirige_ipda", "dirigiu_exterior", "doenca_exterior", "fala_idioma",
             "disciplinado", "curso_ministerial", "termo_prebenda"]
# campo -> classe CSS de largura (equivale aos style="width/max-width" do HTML original)
LARGURAS = {
    "numero": "w40", "uf": "w30", "uf_nasc": "w30", "cong_uf": "w40", "termo_estado": "w80",
    "num_dependentes": "w10", "cong_cep": "w100", "cong_ddd": "w30", "disciplinado_vezes": "w80",
    "pais": "w80",
}


def sim_nao():
    return forms.TypedChoiceField(choices=SIM_NAO, widget=forms.RadioSelect, required=False,
                                  coerce=lambda v: v == "True", empty_value=None)


def escolha(choices):
    return forms.ChoiceField(choices=choices, widget=forms.RadioSelect, required=False)


class ObreiroForm(forms.ModelForm):
    funcao = escolha(FUNCAO)
    termo_cargo = escolha(CARGO_TERMO)
    comp_cargo = escolha(CARGO_COMPROMISSO)

    class Meta:
        model = Obreiro
        exclude = ["criado_em", "atualizado_em"]
        widgets = {
            "foto": forms.FileInput(attrs={"accept": "image/*"}),
            "motivo_volta": forms.Textarea(attrs={"rows": 2}),
            "melhor_ipda": forms.Textarea(attrs={"rows": 3}),
            "disciplina_motivo": forms.Textarea(attrs={"rows": 3}),
            "obs": forms.Textarea(attrs={"rows": 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for nome in BOOLEANOS:
            self.fields[nome] = sim_nao()
            self.fields[nome].initial = getattr(self.instance, nome, None)
        for nome, css in LARGURAS.items():
            if nome in self.fields:
                self.fields[nome].widget.attrs["class"] = css


FilhoFormSet = inlineformset_factory(
    Obreiro, Filho, fields=["nome", "data_nasc"], extra=3, max_num=3, can_delete=False)
GestaoFormSet = inlineformset_factory(
    Obreiro, IPDADirigida, fields=["ano", "ipda", "uf", "tempo"], extra=10, max_num=10,
    can_delete=False,
    widgets={"ano": forms.TextInput(attrs={"class": "w60"}), "uf": forms.TextInput(attrs={"class": "w40"})})
