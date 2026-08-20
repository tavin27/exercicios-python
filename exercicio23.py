def zipper(lista1, lista2):
    intervalo_maximo = min(len(lista1), len(lista2))
    return [ (lista1[i] + lista2[i])  for i in range(intervalo_maximo)]

lista1 = [1, 2, 3, 4]
lista2 = [1, 2, 3, 4, 5, 6,]
print(zipper(lista1, lista2))




