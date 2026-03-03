from django.urls import path
from . import views 

urlpatterns = [
    path('cadastrar/', views.cadastrar_view, name='cadastrar'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('relatorio-reservas/', views.relatorio_reservas, name='relatorio_reservas'),
]