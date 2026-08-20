
import json

caminho_arquivo_caneta = "Dados da caneta.json"

class Caneta:
    def __init__(self, nome, cor):
        self.nome = nome
        self.cor = cor

    def escrever(self):
        return f"Você está escrevendo utilizando sua {self.nome}, com a cor {self.cor}"

bic = Caneta("Bic", "Azul")

dados = bic.__dict__

with open(caminho_arquivo_caneta, "w", encoding="utf8") as arquivo:
    json.dump(
        dados,
        arquivo,
        ensure_ascii=False,
        indent=2
    )


