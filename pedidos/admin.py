from django.contrib import admin
from .models import Produto, Pedido, ItemPedido


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):

    list_display = ('id', 'nome', 'categoria', 'preco', 'disponivel')

    list_filter = ('categoria', 'disponivel')

    search_fields = ('nome',)

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    
    list_display = ('id', 'nome_cliente', 'data_pedido', 'status')
    
    list_filter = ('status', 'data_pedido')
    
    list_fields = ('nome_cliente',)
    
@admin.register(ItemPedido)
class ItemPedidoAdmin(admin.ModelAdmin):
    
    list_display = ('id', 'pedido', 'produto', 'quantidade', 'preco_unitario') 
