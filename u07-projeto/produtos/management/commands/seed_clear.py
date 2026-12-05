import os
import shutil
from django.core.management.base import BaseCommand
from django.conf import settings
from produtos.models import Elevador

class Command(BaseCommand):
    help = "Apaga todos os elevadores do banco e limpa a pasta media/elevadores."

    def handle(self, *args, **options):
        # TRAVA DE SEGURANÇA: Impede rodar em produção
        if not settings.DEBUG:
            self.stdout.write(self.style.ERROR("🚫 ERRO FATAL: Este comando só pode ser rodado em ambiente de desenvolvimento (DEBUG=True)."))
            return

        self.stdout.write(self.style.WARNING("🧹 Limpando o banco de dados..."))
        
        total = Elevador.objects.count()
        Elevador.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f"✅ {total} elevadores apagados do banco."))
        
        pasta_media = os.path.join(settings.BASE_DIR, 'media', 'elevadores')
        
        if os.path.exists(pasta_media):
            shutil.rmtree(pasta_media) # Apaga a pasta toda
            os.makedirs(pasta_media)   # Recria vazia
            self.stdout.write(self.style.SUCCESS("📁 Pasta media/elevadores esvaziada."))
        else:
            self.stdout.write(self.style.WARNING("⚠️ Pasta media/elevadores não existia."))

        self.stdout.write(self.style.SUCCESS("🚀 Ambiente limpo! Pronto para um novo teste."))