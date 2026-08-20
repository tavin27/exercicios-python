
def contagem_regressiva(numero):
    print(numero)

    if numero == 0:
        print("Fim!")
        return
    
    numero -= 1
    return contagem_regressiva(numero)

contagem_regressiva(5)