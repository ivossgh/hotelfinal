from django.utils import timezone
from django.db import models

class Quarto(models.Model):
    QUARTO_TIPO = [
        ('S', 'Solteiro'),
        ('C', 'Casal'),
        ('F', 'Familia'),
    ]

    QUARTO_STATUS = [
        ('L', 'Limpo'),
        ('S', 'Sujo'),
        ('E', 'Em Limpeza'),
    ]

    QUARTO_ESTADO = [
        ('D','Disponivel'),
        ('O','Ocupado'),
        ('R','Reservado'),
        ('M','Manutenção'),
    ]

    numero = models.CharField(max_length=10, unique=True)
    tipo = models.CharField(max_length=1, choices=QUARTO_TIPO)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    status_limpeza = models.CharField(max_length=1, choices=QUARTO_STATUS)
    status_quarto = models.CharField(max_length=1, choices=QUARTO_ESTADO)
    descricao = models.TextField()
    # QUando cadastrar um quarto a imagem la vai ser salva na nossa pasta media
    imagem = models.ImageField(upload_to='media/', null=True, blank=True)

    def __str__(self):
        return f'Quarto {self.numero} - {self.get_tipo_display()}'

    @property
    def reserva_atual(self):
        """
        Busca se existe uma reserva ativa para o dia de hoje.
        """
        # timezone.now() do Django funciona corretamente com USE_TZ=True
        hoje = timezone.now().date()
        
        # O filtro abaixo busca reservas que cobrem a data de hoje
        return self.reservas.filter(
            data_check_in__lte=hoje,
            data_check_out__gt=hoje
        ).first()

    @property
    def pode_alugar(self):
        """
        Define se o botão 'Reservar' deve aparecer ou não.
        """
        # 1. Verifica os campos de status manuais
        status_admin_ok = (self.status_quarto == 'D' and self.status_limpeza == 'L')
        
        # 2. Verifica se a property acima encontrou algum hóspede hoje
        esta_vago_hoje = self.reserva_atual is None
        
        return status_admin_ok and esta_vago_hoje