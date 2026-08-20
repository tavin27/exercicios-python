class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
    
    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        if valor >= 0:
            self._saldo = valor
        else:
            print("O saldo não pode ser negativo")

conta = ContaBancaria("Otavio", 1000)

print(conta.saldo)

conta.saldo = 1500
print(conta.saldo)

conta.saldo = -500
print(conta.saldo)