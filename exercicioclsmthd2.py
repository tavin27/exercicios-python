class Produto:
    def __init__(self, nome, preco, categoria):
        self.nome = nome
        self.preco = preco
        self.categoria = categoria
    
    @classmethod
    def criar_promocao(cls, nome):
        return cls(nome, 999.90, "Promoção")
    
    @classmethod
    def criar_por_string(cls, string):
        nome, preco_str, categoria = string.split(";")
        preco = float(preco_str)
        return cls(nome, preco, categoria)

p1 = Produto("Notebook", 3500.0, "Eletronicos")
p2 = Produto.criar_promocao("Teclado")
p3 = Produto.criar_por_string("Mouse;149.90;Periféricos")

print(p1.nome, p1.preco, p1.categoria)
print(p2.nome, p2.preco, p2.categoria)
print(p3.nome, p3.preco, p3.categoria)