gen_quadrados = (numero * numero for numero in range(1, 6) )

def gerador_letras(palavra="ABCD"):
        for letra in palavra:
            yield letra

def mestre_gerador(gen_1, gen_2):
    yield from gen_1
    yield from gen_2

resultado_final = mestre_gerador(gen_quadrados, gerador_letras())
for item in resultado_final:
    print(item)