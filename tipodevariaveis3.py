combustivel_empresa = 0.0

def gerenciador_carro(quilometragem= 0, mensagem_alerta = ""):
    def registrador_viagem(acao, valor=None, combustivel = 0.0):
        nonlocal quilometragem, mensagem_alerta
        global combustivel_empresa

        if acao == "Dirigir":
            if valor is not None:
                quilometragem += valor
                combustivel_empresa += combustivel
        elif acao == "Alerta":
            if valor is not None:
                mensagem_alerta = valor
            else:
                mensagem_alerta = "não tem nenhum alerta"
        
        return f"A quilometragem rodada foi de {quilometragem},  o ultimo alerta foi: {mensagem_alerta}, o consumo total da empresa foi de {combustivel_empresa}"
    
    return registrador_viagem


carro_1 = gerenciador_carro()
carro_2 = gerenciador_carro()

print(carro_1("Dirigir", 10))
print(carro_1("Alerta", "Pneu Furado"))

print("-" * 40)

print(carro_2("Dirigir", 200))
print(carro_2("Alerta"))


