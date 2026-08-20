def valor_desconto(desconto):
    def valor(preco):
        return  preco - (preco * (desconto/ 100))
    return valor

desconto10 = valor_desconto(10)
desconto20 = valor_desconto(20)
desconto30 = valor_desconto(30)

print(desconto10(200))
print(desconto20(450))
print(desconto30(355))