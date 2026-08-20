faturamento_total = 0

def gerenciador_compra(carrinho = 0, cupom = 0):
    def registrador(acao ,valor= 0.0):
        nonlocal carrinho, cupom
        global faturamento_total

        if acao == "Adicionar Compra":
            carrinho += valor
            faturamento_total += valor

        elif acao == "Adicionar Cupom":
            if cupom == 0:
                desconto = carrinho * 0.10
                carrinho -= desconto
                faturamento_total -= desconto

                cupom += 1
                print("Cupom de 10% aplicado com sucesso!")
            else:
                print("Voce ja utilizou esse cupom")
            

        return f"O valor total da compra do cliente foi de {carrinho:.2f}, e o faturamento total foi de {faturamento_total:.2f} "

    return registrador


cliente_1 = gerenciador_compra()

print(cliente_1("Adicionar Compra", 100))
print(cliente_1("Adicionar Compra", 200))
print(cliente_1("Adicionar Cupom"))
print(cliente_1("Adicionar Cupom"))



print("-" * 20)
cliente_2 = gerenciador_compra()

print(cliente_2("Adicionar Compra", 500))



            


