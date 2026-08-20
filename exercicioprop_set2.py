class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
    
    @property
    def saldo(self):
        return self._saldo
    
    @saldo.setter
    def saldo(self, valor):
        if valor < 0:
            print("O valor nao pode ser negativo")
        elif valor > 100000:
            print("O valor não pode ser maior que 100.000")
        else:
            self._saldo = valor
       
        

    @property
    def status(self):
        if self._saldo >= 0 and self._saldo <= 9999:
            return "Conta normal"
        else:
            return "Conta Premium"

conta = ContaBancaria("Giovanna", 1500)

print(conta.saldo)
print(conta.status)

conta.saldo = -444

print(conta.saldo)

conta.saldo = 1000000
print(conta.saldo)
        
        