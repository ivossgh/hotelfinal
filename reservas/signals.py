from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Cliente

@receiver(post_save, sender=User)
def criar_perfil_cliente(sender, instance, created, **kwargs):
    if created:
        # Se um novo usuário foi criado, cria um cliente vinculado a ele
        Cliente.objects.create(usuario=instance, nome=instance.username, email=instance.email)

@receiver(post_save, sender=User)
def salvar_perfil_cliente(sender, instance, **kwargs):
    # Garante que se o User for salvo, o Cliente também seja
    if hasattr(instance, 'cliente'):
        instance.cliente.save()