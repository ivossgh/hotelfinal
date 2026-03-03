from django.shortcuts import render, redirect, get_object_or_404
from quartos.models import Quarto
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

def lista_quartos(request):
    quartos = Quarto.objects.all()
    context = {'quartos':quartos}
    return render(request, 'lista_quartos.html', context)


def limpeza_quartos_view(request):
    # Se o usuário clicar no botão "Concluir Limpeza"
    if request.method == 'POST':
        quarto_id = request.POST.get('quarto_id')
        quarto = get_object_or_404(Quarto, id=quarto_id)
        
        # Ajuste 'status_limpeza' e 'LIMPO' conforme os nomes no seu Model
        quarto.status_limpeza = 'L' 
        quarto.save()
        return redirect('limpeza_quartos')

    # Lista apenas quartos sujos ou em manutenção
    # Use 'exclude' para ocultar os já limpos
    quartos_para_limpar = Quarto.objects.exclude(status_limpeza='L')
    
    return render(request, 'limpeza.html', {'quartos': quartos_para_limpar})



# LISTAR (Read) - Esta você já deve ter, mas aqui está a versão CBV
class QuartoListView(ListView):
    model = Quarto
    template_name = 'quarto_list.html'
    context_object_name = 'quartos'

# CRIAR (Create)
class QuartoCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Quarto
    fields = ['numero', 'tipo', 'preco', 'status_limpeza', 'status_quarto', 'descricao', 'imagem']
    template_name = 'quarto_form.html'
    success_url = reverse_lazy('lista_quartos')
    permission_required = 'quartos.add_quarto'

# EDITAR (Update)
class QuartoUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Quarto
    fields = ['numero', 'tipo', 'preco', 'status_limpeza', 'status_quarto', 'descricao', 'imagem']
    template_name = 'quarto_form.html'
    success_url = reverse_lazy('lista_quartos')
    permission_required = 'quartos.change_quarto'

# DELETAR (Delete)
class QuartoDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Quarto
    template_name = 'quarto_confirm_delete.html'
    success_url = reverse_lazy('lista_quartos')
    permission_required = 'quartos.delete_quarto'