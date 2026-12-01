from django.urls import path

from . import views

app_name = "salao"
urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("processo/<int:pk>/", views.processo, name="processo"),
    path("<slug:slug>/", views.lista, name="lista"),
    path("<slug:slug>/novo/", views.editar, name="novo"),
    path("<slug:slug>/<int:pk>/editar/", views.editar, name="editar"),
    path("<slug:slug>/<int:pk>/imprimir/", views.imprimir, name="imprimir"),
    path("<slug:slug>/<int:pk>/excluir/", views.excluir, name="excluir"),
]
