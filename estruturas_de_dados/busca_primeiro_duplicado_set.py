
    # O SEGREDO ESTÁ AQUI:
    # A sua variável vazio = set() precisa ficar AQUI DENTRO.
    # Assim, toda vez que o Python for ler uma nova lista de números, 
    # ele cria um set "limpinho" e esquece os números da lista anterior.
    
    # E aqui embaixo entra o seu código:
    # for i in lista_interna:
    #     ...


lista_de_listas_de_inteiros = [
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    [9, 1, 8, 9, 9, 7, 2, 1, 6, 8],
    [1, 3, 2, 2, 8, 6, 5, 9, 6, 7],
    [3, 8, 2, 8, 6, 7, 7, 3, 1, 9],
    [4, 8, 8, 8, 5, 1, 10, 3, 1, 7],
    [1, 3, 7, 2, 2, 1, 5, 1, 9, 9],
    [10, 2, 2, 1, 3, 5, 10, 5, 10, 1],
    [1, 6, 1, 5, 1, 1, 1, 4, 7, 3],
    [1, 3, 7, 1, 10, 5, 9, 2, 5, 7],
    [4, 7, 6, 5, 2, 9, 2, 1, 2, 1],
    [5, 3, 1, 8, 5, 7, 1, 8, 8, 7],
    [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
]

for lista_interna in lista_de_listas_de_inteiros:
    vazio = set()
    encontrou_duplicado = False

    for numero in lista_interna:
        if numero in vazio:
            print(numero)
            encontrou_duplicado = True
            break
        else:
            vazio.add(numero)

    if not encontrou_duplicado:
        print(-1)