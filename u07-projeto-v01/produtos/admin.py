from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import Elevador

# 1. Define quais campos a planilha vai importar/exportar
class ElevadorResource(resources.ModelResource):
    class Meta:
        model = Elevador
        fields = ('id', 'nome', 'categoria', 'preco', 'estoque', 'ativo')

# 2. Configura o Admin com os botões
@admin.register(Elevador)
class ElevadorAdmin(ImportExportModelAdmin):
    resource_class = ElevadorResource
    list_display = ("nome", "categoria", "preco", "estoque", "ativo")
    list_filter = ("categoria", "ativo")
    search_fields = ("nome",)
    
    # Permite editar preço e estoque direto na lista
    list_editable = ("preco", "estoque", "ativo")
    
    # Cria a ação de descadastrar em massa (apenas inativa, não apaga do banco)
    actions = ['desativar_selecionados']

    @admin.action(description='Desativar elevadores selecionados (Inativar)')
    def desativar_selecionados(self, request, queryset):
        atualizados = queryset.update(ativo=False)
        self.message_user(request, f"{atualizados} elevadores foram desativados com sucesso.")