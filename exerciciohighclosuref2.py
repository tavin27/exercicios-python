def boas_vindas(nome, plataforma):
    return f"Ola {nome} seja bem vindo ao {plataforma}"

def despedida(nome, plataforma):
    return f"Ola {nome} voce esta saindo do {plataforma}"

def criar_mensagem(funcao, plataforma):
    def interna(nome):
        return funcao(nome, plataforma)
    return interna

boas_vindas_insta = criar_mensagem(boas_vindas, "Instagram")
despedida_whats = criar_mensagem(despedida,"Whatsapp")

print(despedida_whats("Carlos"))
print(boas_vindas_insta("Ana"))