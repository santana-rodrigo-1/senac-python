import csv
import os
from django.core.management.base import BaseCommand
from django.conf import settings
from django.core.files import File
from produtos.models import Elevador

class Command(BaseCommand):
    help = "Popula o banco com dados de teste (com placeholder) OU importa de uma planilha CSV."

    def add_arguments(self, parser):
        parser.add_argument(
            '--planilha',
            action='store_true',
            help='Importa dados de um arquivo importar.csv em vez de usar os dados fixos.',
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING("Limpando banco de dados..."))
        Elevador.objects.all().delete()

        if options['planilha']:
            self.importar_planilha()
        else:
            self.criar_dados_fixos()

    def importar_planilha(self):
        caminho_csv = os.path.join(settings.BASE_DIR, 'importar.csv')

        if not os.path.exists(caminho_csv):
            self.stdout.write(self.style.ERROR(f"❌ Arquivo {caminho_csv} não encontrado na raiz do projeto!"))
            return

        self.stdout.write(self.style.WARNING("🔄 Lendo planilha e cadastrando elevadores..."))
        contador = 0
        
        pasta_fotos = os.path.join(settings.BASE_DIR, 'core', 'static', 'core', 'img', 'seed')

        with open(caminho_csv, mode='r', encoding='utf-8') as arquivo:
            leitor = csv.DictReader(arquivo)

            for linha in leitor:
                if not linha.get('nome', '').strip():
                    continue

                try:
                    elevador = Elevador(
                        nome=linha['nome'],
                        categoria=linha['categoria'],
                        preco=float(linha['preco']),
                        estoque=int(linha['estoque']),
                        ativo=True
                    )

                    # Regra da imagem: se a planilha indicar uma foto, usa ela. Senão, usa o placeholder.
                    nome_arquivo = linha.get('arquivo_imagem')
                    arquivo_para_salvar = nome_arquivo if nome_arquivo else "elevador-placeholder.png"
                    
                    caminho_foto = os.path.join(pasta_fotos, arquivo_para_salvar)
                    
                    if os.path.exists(caminho_foto):
                        with open(caminho_foto, 'rb') as f:
                            elevador.imagem.save(arquivo_para_salvar, File(f), save=True)
                    else:
                        self.stdout.write(self.style.WARNING(f"  [!] Foto {arquivo_para_salvar} não encontrada. Salvando sem foto."))
                        elevador.save()
                        
                    contador += 1
                    self.stdout.write(self.style.SUCCESS(f"  [+] Importado: {elevador.nome}"))
                
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f"  [!] Erro na linha {linha.get('nome', 'Desconhecido')}: {e}"))

        self.stdout.write(self.style.SUCCESS(f"🎉 Finalizado! {contador} elevadores importados da planilha."))

    def criar_dados_fixos(self):
        self.stdout.write(self.style.WARNING("🎲 Criando dados fixos de demonstração..."))

        elevadores_seed = [
            {"nome": "ElevaHome 300", "categoria": "Residencial", "preco": 45000.00, "estoque": 10, "foto": "ElevaHome300.png"},
            {"nome": "ElevaHome 500", "categoria": "Residencial", "preco": 65000.00, "estoque": 8, "foto": "ElevaHome500.png"},
            {"nome": "ElevaHome Prime 700", "categoria": "Residencial", "preco": 78000.00, "estoque": 6, "foto": None},
            {"nome": "ElevaOffice 800", "categoria": "Comercial", "preco": 95000.00, "estoque": 5, "foto": "ElevaOffice800.png"},
            {"nome": "ElevaOffice 1600", "categoria": "Comercial", "preco": 145000.00, "estoque": 3, "foto": "ElevaOffice1600.png"},
            {"nome": "ElevaSky Panorâmico", "categoria": "Comercial", "preco": 165000.00, "estoque": 2, "foto": None},
            {"nome": "ElevaCare 1000", "categoria": "Hospitalar", "preco": 125000.00, "estoque": 4, "foto": "ElevaCare1000.png"},
            {"nome": "ElevaCare 1800", "categoria": "Hospitalar", "preco": 185000.00, "estoque": 2, "foto": "ElevaCare1800.png"},
            {"nome": "ElevaMax Cargo 3000", "categoria": "Industrial", "preco": 220000.00, "estoque": 1, "foto": None}
        ]

        pasta_fotos = os.path.join(settings.BASE_DIR, 'core', 'static', 'core', 'img', 'seed')

        for dados in elevadores_seed:
            try:
                elevador = Elevador(
                    nome=dados["nome"],
                    categoria=dados["categoria"],
                    preco=dados["preco"],
                    estoque=dados["estoque"],
                    ativo=True
                )

                # REGRA DO PLACEHOLDER: Se não tiver foto, usa o placeholder
                arquivo_para_salvar = dados["foto"] if dados["foto"] else "elevador-placeholder.png"
                
                caminho_foto = os.path.join(pasta_fotos, arquivo_para_salvar)
                
                if os.path.exists(caminho_foto):
                    with open(caminho_foto, 'rb') as f:
                        elevador.imagem.save(arquivo_para_salvar, File(f), save=True)
                else:
                    self.stdout.write(self.style.WARNING(f"  [!] Foto {arquivo_para_salvar} não encontrada. Salvando sem foto."))
                    elevador.save()

                self.stdout.write(self.style.SUCCESS(f"  [+] {elevador.nome} cadastrado."))

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"  [!] Erro ao cadastrar {dados['nome']}: {e}"))

        self.stdout.write(self.style.SUCCESS("Sucesso! 9 elevadores cadastrados. Os sem foto receberam o placeholder."))