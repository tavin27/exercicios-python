hora = input("Digite a hora para saber qual é a saudação adequeada: ")

try:
    hora_int = int(hora)

    if hora_int <= 11:
            print("A saudação adequeada é bom dia")
    elif hora_int <= 17:
            print("A saudação adequada é Boa tarde")
            
    else:
            print("A saudação adequada é boa noite")
except:
       print("Voce nao digitou um numero inteiro")
