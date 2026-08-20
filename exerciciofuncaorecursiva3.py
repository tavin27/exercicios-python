def fatorial(n):

    if n == 1:
        return 1

    return n * fatorial(n - 1)

resultado = fatorial(4)

print(resultado)