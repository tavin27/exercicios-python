class Funcionario:
    def __init__(self, nome, salario, cargo):
        self.nome = nome
        self.salario = salario
        self.cargo = cargo

    @classmethod
    def criar_estagiario(cls, nome):
        return cls(nome, 1500.0, "Estagiario")

    @classmethod
    def criar_string(cls,dados_str):
        nome, salario_str, cargo = dados_str.split("-")
        salario = float(salario_str)
        return cls(nome, salario, cargo)

f1 = Funcionario("Maria", 8000.0, "Gerente")
f2 = Funcionario.criar_estagiario("Pedro")
f3 = Funcionario.criar_string("Ana-4500.0-Analista")

print(f1.nome, f1.salario, f1.cargo)
print(f2.nome, f2.salario, f2.cargo)
print(f3.nome, f3.salario, f3.cargo)