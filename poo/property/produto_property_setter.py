class Produto:
    def __init__(self,nome,preco,estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
    
    @property
    def categoria(self):
        if self.preco <= 100:
            return "Barato"
        elif self.preco <= 999:
            return "Médio"
        else:
            return "Caro"

    @property
    def valor_estoque(self):
        valor_estoque = self._preco * self._estoque
        return valor_estoque
    
    @property
    def preco(self):
        return self._preco
    
    @property
    def estoque(self):
        return self._estoque
    
    @preco.setter
    def preco(self, valor):
        if valor < 0:
            print("O preço não pode ser negativo")
        elif valor > 10000:
            print("O preço não pode ser maior que R$ 10.000")
        else:
            self._preco = valor
    
    @estoque.setter
    def estoque(self, valor):
        if valor >= 0:
            self._estoque = valor
        else:
            print("O estoque não pode ser negativo")
    
    def aumentar_estoque(self, valor):
        self.estoque += valor
        return self.estoque
    
    def diminuir_estoque(self, valor):
        if self.estoque >= valor:
            self.estoque -= valor
            return self.estoque
        else:
            print("O estoque não pode ficar negativo")


produto = Produto("Teclado", 250, 10)

print(produto.preco)
print(produto.estoque)

produto.preco = 300

produto.aumentar_estoque(5)
print(produto.estoque)


produto.diminuir_estoque(3)
print(produto.estoque)


print(produto.valor_estoque)
print(produto.categoria)