from django.urls import path

from . import views

app_name = "batismo"
urlpatterns = [
    path("", views.lista, name="lista"),
    path("nova/", views.autorizacao, name="nova"),
    path("<int:pk>/", views.autorizacao, name="editar"),
    path("<int:pk>/excluir/", views.excluir, name="excluir"),
]
