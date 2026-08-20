class ContaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self.saldo = saldo_inicial

        boas_vindas = f"Parabens {self.titular} sua conta foi criada"
        print(boas_vindas)
    
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            return f"Deposito de R$ {valor:.2f} realizado com sucesso!"
        else:
            return f"O valor tem que ser maior com 0"
    
    def sacar(self,valor):
        if valor > 0 and valor <=  self.saldo:
            self.saldo -= valor
            print(f"O valor sacado foi: {valor}, e o saldo restante: {self.saldo}")
            return True
        else:
            print("Slado insuficiente pra realizar o saque")
            return False
    
    def transferir(self, valor, conta_destino):
        if self.sacar(valor):
            conta_destino.depositar(valor)
            return f"Transferencia de R$ {valor} realizada com sucesso para {conta_destino.titular}"
        else:
            return "Falha na transferencia: saldo insuficiente"

conta1 = ContaBancaria(titular="Otávio", saldo_inicial=500.00)
conta2 = ContaBancaria(titular="Maria", saldo_inicial=100.00)

print(conta1.depositar(150.0))
print(conta2.sacar(50.0))

print(conta1.transferir(200, conta2))

print(f"Saldo final do conta {conta1.titular}: R$ {conta1.saldo}")
print(f"Saldo final do conta {conta2.titular}: R$ {conta2.saldo}")