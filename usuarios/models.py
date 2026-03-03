from django.db import models # criar as tabelas do banco de dados, precisamos dela 
from django.contrib.auth.models import User
from django.conf import settings # para criar a tabela de funcionários, que é uma extensão da tabela de usuários do Django

# Minha tabela clientes no banco
class Cliente(models.Model):
    # Este campo é o que resolve o erro "AttributeError: 'User' object has no attribute 'cliente'"
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='cliente' # O related_name vai aqui!
    )
    nome = models.CharField(max_length=100) # Removido o related_name daqui
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=15)
    cpf = models.CharField(max_length=14, unique=True)

    def __str__(self):
        return self.nome

# Minha tabela funcionario no banco
class Funcionario(models.Model):
    # Caixinha de selecao
    TIPO_CARGO = [
        ('R','Recepcionista'),
        ('A','Administrador'),
        ('L','Limpeza'),
    ]
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    cargo = models.CharField(max_length=1, choices=TIPO_CARGO)
    
# Mostro o nome e o cargo do funcionário no admin, ao invés do id
    def __str__(self):        
        return f'{self.usuario.username} - {self.get_cargo_display()}'
    

    


