# produtos/signals.py
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Elevador
from core.models import LogAuditoria

@receiver(post_save, sender=Elevador)
def registrar_criacao_alteracao(sender, instance, created, **kwargs):
    if created:
        acao = 'CRIACAO'
        detalhes = f"Criou o elevador: {instance.nome} | Preço: R$ {instance.preco}"
    else:
        acao = 'ALTERACAO'
        detalhes = f"Alterou o elevador: {instance.nome} | Preço: R$ {instance.preco} | Estoque: {instance.estoque}"
    
    LogAuditoria.objects.create(
        usuario=None, 
        acao=acao,
        modelo_afetado="Elevador",
        detalhes=detalhes
    )

@receiver(post_delete, sender=Elevador)
def registrar_exclusao(sender, instance, **kwargs):
    LogAuditoria.objects.create(
        usuario=None,
        acao='EXCLUSAO',
        modelo_afetado="Elevador",
        detalhes=f"Excluiu o elevador: {instance.nome}"
    )
