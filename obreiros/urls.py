from django.urls import path

from . import views

app_name = "obreiros"
urlpatterns = [
    path("", views.lista, name="lista"),
    path("novo/", views.ficha, name="novo"),
    path("<int:pk>/", views.ficha, name="editar"),
    path("<int:pk>/excluir/", views.excluir, name="excluir"),
]
