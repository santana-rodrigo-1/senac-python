from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Perfil(models.Model):
    usuario = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="perfil"
    )
    telefone = models.CharField(max_length=20, blank=True, null=True)
    endereco = models.CharField(max_length=255, blank=True, null=True)
    cidade = models.CharField(max_length=100, blank=True, null=True)
    cep = models.CharField(max_length=10, blank=True, null=True)

    def __str__(self):
        return f"Perfil de {self.usuario.username}"


@receiver(post_save, sender=User)
def gerenciar_perfil(sender, instance, created, **kwargs):
    if created:
        Perfil.objects.create(usuario=instance)
    else:
        Perfil.objects.get_or_create(usuario=instance)


class LogAuditoria(models.Model):
    TIPO_CHOICES = (
        ("CRIACAO", "Criação"),
        ("ALTERACAO", "Alteração"),
        ("EXCLUSAO", "Exclusão"),
        ("LOGIN", "Login"),
    )

    usuario = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, verbose_name="Quem fez"
    )
    acao = models.CharField(max_length=20, choices=TIPO_CHOICES, verbose_name="Ação")
    modelo_afetado = models.CharField(max_length=50, verbose_name="O que foi alterado")
    detalhes = models.TextField(verbose_name="Detalhes da ação")
    data_hora = models.DateTimeField(auto_now_add=True, verbose_name="Quando")

    def __str__(self):
        return f"{self.usuario} - {self.acao} em {self.modelo_afetado}"

    class Meta:
        verbose_name = "Log de Auditoria"
        verbose_name_plural = "Logs de Auditoria"
        ordering = ["-data_hora"]
