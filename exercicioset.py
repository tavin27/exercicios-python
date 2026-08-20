lista_teste = [1, 5, 2, 8, 5, 3, 2]
vazio = set()

for i in lista_teste:
    if i in vazio:
        print(i)
        break
    else:
        vazio.add(i)

    