while True:
    numero = input("Digite o numero que você quer verificar se é par ou impar: ")

    if numero.isdigit():
        numero_int = int(numero)
        break
    else:
        print("Digite um numero valido")
        
    
        
    
    


     
         
    

    

def par_ou_impar(numero_int):
        if numero_int % 2 == 0:
            verificacao = f"O seu numero: {numero_int} é Par"
        
        else:
            verificacao = f"O seu numero: {numero_int} é Impar"
        
        return verificacao 

resultado =  par_ou_impar(numero_int)
print(resultado)


     
        
     
         
         
         