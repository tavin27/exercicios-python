class Funcionario:
    def __init__(self, nome, salario, cargo):
        self.nome = nome
        self.salario = salario
        self.cargo = cargo

    @classmethod
    def criar_estagiario(cls, nome):
        return cls(nome, 1500.0, "Estagiário")

    @staticmethod
    def validar_salario(salario):
        if salario > 0:
            return True
        else:
            return False

    def aumentar_salario(self, porcentual):
         self.salario += self.salario * porcentual / 100
         return self.salario 
        
         

    def mostrar_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Salario: {self.salario}")
        print(f"Cargo: {self.cargo}")

f1 = Funcionario("Carlos", 3000, "Desenvolvedor")
print(f1.aumentar_salario(10))
print(f1.aumentar_salario(20))

f2 = Funcionario.criar_estagiario("Ana")
print(Funcionario.validar_salario(3000))
print(Funcionario.validar_salario(-500))

f1.mostrar_dados()
f2.mostrar_dados()