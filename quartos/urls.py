from django.urls import path
from . import views

urlpatterns = [
    path('quartos/', views.lista_quartos, name="lista_quartos"),
    path('limpeza/', views.limpeza_quartos_view, name="limpeza_quartos"),




    path('quartos/', views.QuartoListView.as_view(), name='lista_quartos'),
    path('quartos/novo/', views.QuartoCreateView.as_view(), name='quarto_criar'),
    path('quartos/<int:pk>/editar/', views.QuartoUpdateView.as_view(), name='quarto_editar'),
    path('quartos/<int:pk>/deletar/', views.QuartoDeleteView.as_view(), name='quarto_deletar'),

]