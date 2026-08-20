def multiplicacao(multiplicador):
    def outra_funcao(numero):
        return multiplicador * numero
    return outra_funcao
        
        
duplicador = multiplicacao(2)
triplicador = multiplicacao(3)
quadriplicador = multiplicacao(4)

print(duplicador(15))
print(triplicador(15))
print(quadriplicador(15))



    
    