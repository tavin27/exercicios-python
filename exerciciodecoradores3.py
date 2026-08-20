
def tentar_novamente(max_tentativas=3):
    def decorador(func):
        def wrapper(*args, **kwargs):
            for tentativa in range(1, max_tentativas + 1):
                try:
                    resultado = func(*args, **kwargs)
                    print(f"[Sucesso] Executado na tentativa {tentativa}")
                    return resultado
                except Exception as erro:
                    print(f"[AVISO] Tentativa {tentativa} falhou: {erro}")

            print("Todas as tentativas falharam")
            return None

        return wrapper
    return decorador

contador = 0

@tentar_novamente(max_tentativas=3)
def conectar_banco():
    global contador
    contador += 1

    if contador < 3:
        raise ConnectionError("Servidor fora do ar")

    return "Conexão Estabelecida!"

print(conectar_banco())
