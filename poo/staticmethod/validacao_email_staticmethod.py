class Usuario:
    def __init__(self, nome, email, idade):
        self.nome = nome
        self.email = email
        self.idade = idade

    @staticmethod
    def validar_email(email):
        if "@" in email and "." in email:
            return True
        else:
            return False
    
    def mostrar_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Email: {self.email}")
        print(f"Idade: {self.idade}")

u1 = Usuario("Otávio", "otavio@email.com", 19)
u1.mostrar_dados()


print(Usuario.validar_email("joao@email.com"))
print(Usuario.validar_email("jovaemail.com"))