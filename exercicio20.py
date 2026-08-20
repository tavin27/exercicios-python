produtos = [{"nome": "Produto 5", "preco": 10.00},
{"nome": "Produto 1", "preco" : 22.32},
{"nome": "Produto 3", "preco" : 10.11},
{"nome": "Produto 2", "preco" : 105.87},
{"nome": "Produto 4", "preco" : 69.90}]

novos_produtos = [{**produtos, "preco" : produtos["preco"] * 1.10} for produtos in produtos]

#for produto in novos_produtos:
    #print(f"Nome: {produto["nome"]} | Preço: R$ {produto["preco"]:.2f} ")

produtos_ordenados_por_nome = sorted(novos_produtos, key=lambda n: n["nome"] )
produtos_ordenados_por_preco = sorted(novos_produtos, key=lambda p: p["preco"])



for produto in produtos_ordenados_por_nome:
    print(f"Nome: {produto["nome"]} | Preço: R$ {produto["preco"]:.2f} ")

print("----------------------------------")

for produto in produtos_ordenados_por_preco:
    print(f"Nome: {produto["nome"]} | Preço: R$ {produto["preco"]:.2f} ")