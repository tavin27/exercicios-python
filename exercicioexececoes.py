def deve_ser_string(valor):
    if not isinstance(valor, str):
       raise TypeError(f"{valor} precisa ser um texto")

def deposito_positivo(valor):
    if valor <= 0:
        raise ValueError(f"O deposito de {valor} precisa ser maior que R$ 0.00 ")

def criar_conta(nome, deposito_inicial):
    deve_ser_string(nome)
    deposito_positivo(deposito_inicial)
    print(f"Conta de {nome} criada com sucesso!")

try:
    resultado = criar_conta("Carlos", -50)    
except TypeError as erro:
    print(f"Erro de Tipo: {erro}")
except ValueError as e:
    print(f"Erro de Valor: {e}")
else:
    print("A sua conta foi criada com sucesso")
finally:
    print("Conexão com o banco finalizada")
