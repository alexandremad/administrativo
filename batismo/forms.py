from django import forms

from .models import Autorizacao

FORMATOS = ["%d/%m/%Y", "%d/%m/%y", "%d-%m-%Y"]


def data_field():
    return forms.DateField(
        required=False, input_formats=FORMATOS,
        widget=forms.DateInput(format="%d/%m/%Y", attrs={"placeholder": "dd/mm/aaaa", "maxlength": "10"}))


class AutorizacaoForm(forms.ModelForm):
    data_nasc = data_field()
    dia_batismo = data_field()

    class Meta:
        model = Autorizacao
        exclude = ["criado_em"]
