def aplicar_desconto(preco, porcentagem):
    return preco - (preco * (porcentagem / 100))

def aplicar_imposto(preco, porcentagem):
    return preco + (preco * (porcentagem / 100))

def criar_calculadora(funcao, porcentagem):
    def interna(preco):
        return funcao(preco, porcentagem)
    return interna

desconto_10 = criar_calculadora(aplicar_desconto, 10)
imposto_15 = criar_calculadora(aplicar_imposto, 15)

print(desconto_10(100))
print(imposto_15(100))