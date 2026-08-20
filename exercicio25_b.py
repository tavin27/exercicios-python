
import json


from exercicio25_a import caminho_arquivo_caneta, Caneta


    
with open(caminho_arquivo_caneta, "r", encoding="utf8") as arquivo:
           dados = json.load(arquivo)
           c1 = Caneta(**dados)

           print(c1.nome)
           print(c1.cor)
           
  




    



           
