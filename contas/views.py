from django.shortcuts import redirect, render
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import aauthenticate, login, logout
from django.db.models import Sum, Count
from reservas.models import Reserva


def cadastrar_view(request):
    if request.method == 'POST':
        usuario = UserCreationForm(request.POST)
        if usuario.is_valid():
            usuario.save()
            return redirect('login')
    else:
        usuario = UserCreationForm()
    return render(request, 'cadastrar.html', {'usuario': usuario})



def login_view(request):
    if request.method == 'POST':
        # O ideal é usar o próprio form para capturar os dados
        login_form = AuthenticationForm(request, data=request.POST)
        
        if login_form.is_valid():
            user = login_form.get_user() # O form já valida e retorna o usuário
            login(request, user)
            return redirect('lista_quartos')
    else:
        login_form = AuthenticationForm()
    
    return render(request, 'login.html', {'login_form': login_form})

def logout_view(request):
    logout(request)
    return redirect('login')



def relatorio_reservas(request):
    reservas = Reserva.objects.all().order_by('-data_reserva')
    
    # Estatísticas simples
    total_faturamento = reservas.aggregate(Sum('valor_reserva'))['valor_reserva__sum'] or 0
    total_reservas = reservas.count()
    
    context = {
        'reservas': reservas,
        'total_faturamento': total_faturamento,
        'total_reservas': total_reservas,
    }
    return render(request, 'resumo.html', context)