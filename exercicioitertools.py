
from itertools import groupby, count, combinations, product

vendas = [
    {'produto': 'Camiseta', 'categoria': 'Roupas', 'preco': 50},
    {'produto': 'Calça', 'categoria': 'Roupas', 'preco': 120},
    {'produto': 'Tênis', 'categoria': 'Calçados', 'preco': 200},
    {'produto': 'Meia', 'categoria': 'Calçados', 'preco': 20},
    {'produto': 'Boné', 'categoria': 'Acessórios', 'preco': 40},
]

def ordena(vendas):
    return vendas ['categoria']

def print_iter(iterator):
    print(*list(iterator),sep="\n")
    print()

contador = count(1)

for produto in vendas:
    produto['id'] = next(contador)

vendas_agrupadas = sorted(vendas, key=ordena )
grupos = groupby(vendas_agrupadas, key=ordena)


tamanhos = ["M", "G"]
cores = ["Branco", "Preto"]



for chave, grupo in grupos:
    print(chave)
    for produto in grupo:
        print(produto)

print("-" * 100)

print_iter(combinations(vendas, 2))

print("-" * 100)

print_iter(product(cores, tamanhos))
