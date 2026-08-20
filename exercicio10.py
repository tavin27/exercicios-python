palavra_secreta = "Python"
tentativas = 0
letras_acertadas = ""
palavra_certa = ""




while palavra_certa != palavra_secreta :
    letras_digitadas = input("Digite uma letra para descobrir sua palavra: ")
    letras_acertadas += letras_digitadas
        
    palavra_certa = ""
        
    
          
   
    
    
    
    for letras in palavra_secreta:
        if letras.lower() in letras_acertadas:
            palavra_certa += letras
            
        else:
             palavra_certa += "*"
             
             
    print(palavra_certa)   
    
    tentativas += 1
print("Voce acertou")
print(f"Tentativas: {tentativas}")        
    