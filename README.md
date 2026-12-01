# Administrativo IPDA

Projeto Django único que reúne três apps:

| App | Rota | Conteúdo |
|---|---|---|
| `obreiros` | `/obreiros/` | Ficha de Cadastro de Obreiro(a), termo de adesão e compromisso religioso |
| `batismo` | `/batismo/` | Autorização para o Batismo nas Águas |
| `salao` | `/mudanca-salao/` | Solicitação de mudança de salão, declarações, ficha do salão pretendido e contrato de locação |

## Rodar (macOS)
```bash
cd administrativo
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations obreiros batismo salao
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
- Início: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Imagens (colocar antes de imprimir)
- `obreiros/static/obreiros/img/horizontal_portugues.png`
- `batismo/static/batismo/img/logo_batismo.png` (substitua o recorte de baixa resolução pelo original)

## Impressão
A4, margens "Nenhuma" e sem "Cabeçalhos e rodapés".

## Produção
Defina `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0` e `DJANGO_ALLOWED_HOSTS`.
