from django.db import models

class Produto(models.Model):
    
    CATEGORIAS = [
        ('Lanches', 'Lanches'),
        ('Pizzas', 'Pizzas'),
        ('Bebidas', 'Bebidas'),
        ('Sobremesas', 'Sobremesas'),
    ]
    
    nome = models.CharField(max_length=100)
    
    descricao = models.TextField()
    
    preco = models.DecimalField(
        max_digits=8,
        decimal_places=2     
    )
    
    categoria = models.CharField(
        max_length=50,
        choices=CATEGORIAS
    )
       
    disponivel = models.BooleanField(default=True)
    
    def __str__(self):
        return self.nome
    
class Pedido(models.Model):
    
    STATUS = [
        ('Pendente', 'Pendente'),
        ('Preparando', 'Preparando'),
        ('Saiu para entrega', 'Saiu para entrega'),
        ('Entregue', 'Entregue'),
        ('Cancelado', 'Cancelado'),
    ]
    
    nome_cliente = models.CharField(max_length=100)
    
    endereco = models.TextField()
    
    data_pedido = models.DateTimeField(auto_now_add=True)
    
    status = models.CharField(
        max_length=30,
        choices=STATUS,
        default='Pendente'
    )
    
    def __str__(self):
        return f'Pedido {self.id} - {self.nome_cliente}'
    
class ItemPedido(models.Model):
    
    pedido = models.ForeignKey(
        Pedido,
        on_delete=models.CASCADE,
        related_name='itens'
    )
    
    produto = models.ForeignKey(
        Produto,
        on_delete=models.PROTECT
    )
    
    quantidade = models.PositiveBigIntegerField(default=1)
    
    preco_unitario = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )
    
    def __str__(self):
        return f'{self.quantidade}x {self.produto.nome}'
    
    @property
    def subtotal(self):
        return self.quantidade * self.preco_unitario
