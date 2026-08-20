class Usuario:
    def __init__(self, nome, email, nivel):
        self.nome = nome
        self.email = email
        self.nivel = nivel
    
    @classmethod
    def criar_admin(cls, nome, email):
        return cls(nome, email, "Admin")

    @classmethod
    def criar_usuario_comum(cls, nome):
        return cls(nome, "Não informado", "Usuario")

    def mostrar_dados(self):
        print(self.nome,",",self.email,",", self.nivel)

u1 = Usuario("Otávio", "otavio@email", "Admin")
u2 = Usuario.criar_admin("Giovanna", "jova@email")
u3 = Usuario.criar_usuario_comum("Heitor")

print(u1.nome)
print(u1.email)
print(u1.nivel)
print()
print(u2.nome)
print(u2.email)
print(u2.nivel)
print()
print(u3.nome)
print(u3.email)
print(u3.nivel)
print()
u1.mostrar_dados()
print()
u2.mostrar_dados()
print()
u3.mostrar_dados()

        
