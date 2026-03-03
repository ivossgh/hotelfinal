from django.shortcuts import render
from reservas.models import Reserva, Quarto
from django.shortcuts import get_object_or_404

def lista_reservas(request):
    reservas = Reserva.objects.filter(usuario=request.user.cliente).order_by('-data_reserva')
    context = {
        'reservas':reservas
    }
    return render(request, 'lista_reservas.html', context)

def reserva(request, quarto_id):
    quarto = get_object_or_404(Quarto, id=quarto_id)

    if request.method == 'POST':
        entrada = request.POST.get('entrada')
        saida = request.POST.get('saida')

        disponivel = Reserva.objects.filter(quarto=quarto).exclude(
            data_check_out__lte=entrada
        ).exclude(
            data_check_in__gte=saida
        ).exists()

        if disponivel:
            mensseges = 'Quarto não disponível para as datas selecionadas.'
            return render(request, 'reserva.html', {'quarto': quarto, 'mensseges': mensseges})
        
        Reserva.objects.create(
            usuario=request.user.cliente,
            quarto=quarto,
            data_check_in=entrada,
            data_check_out=saida,
            valor_reserva=quarto.preco
        )
        mensseges = 'Reserva realizada com sucesso!'
        return render(request, 'reserva.html', {'quarto': quarto, 'mensseges': mensseges})
    return render(request, 'reserva.html', {'quarto': quarto})