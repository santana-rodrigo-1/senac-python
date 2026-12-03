import os
import shutil
from django.core.management.base import BaseCommand
from django.conf import settings
from produtos.models import Elevador

class Command(BaseCommand):
    help = "Apaga todos os elevadores do banco de dados e limpa a pasta de imagens media/elevadores."

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING("🧹 Iniciando limpeza do ambiente de testes..."))
        
        # 1. Limpa o Banco de Dados
        total = Elevador.objects.count()
        Elevador.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f"✅ {total} elevadores apagados do banco de dados."))
        
        # 2. Limpa a pasta media/elevadores (onde o Django salva os uploads)
        pasta_media = os.path.join(settings.BASE_DIR, 'media', 'elevadores')
        
        if os.path.exists(pasta_media):
            shutil.rmtree(pasta_media) # Apaga a pasta toda
            os.makedirs(pasta_media)   # Recria a pasta vazia
            self.stdout.write(self.style.SUCCESS("📁 Pasta media/elevadores esvaziada com sucesso."))
        else:
            self.stdout.write(self.style.WARNING("⚠️ Pasta media/elevadores não existia."))

        self.stdout.write(self.style.SUCCESS("🚀 Ambiente limpo! Pronto para um novo seed."))