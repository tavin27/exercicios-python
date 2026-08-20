while True:
     operacao = input("Escolha sua operação(+,-,*,**,/,S): ").upper()
     if operacao == "S":
          print("Voce desligou a calculadora")
          break
     try:
          primeiro_numero = input("Digite seu primeiro numero: ")
          segundo_numero = input("Digite seu segundo numero: ")
          numero_1 = float(primeiro_numero)
          numero_2 = float(segundo_numero)

          if operacao == "+":
            soma = numero_1 + numero_2
            print(f"O resultado dessa soma foi de {soma}")
          elif operacao == "-":
           subtracao = numero_1 - numero_2
           print(f'O resultado dessa subtração  foi de {subtracao} ')
          elif operacao == "*":
              multiplicacao = numero_1 * numero_2
              print(f"O resultado dessa multiplicação foi de {multiplicacao}")
          elif operacao == "**":
              exponenciacao = numero_1 ** numero_2
              print(f"O resultado dessa exponenciação foi de {exponenciacao}")
          elif operacao == "/":
              if numero_2 == 0:
                  print(f"Não é possivel dividir {numero_1} por 0")
              else:
                  divisao = numero_1 / numero_2
                  print(f"O resultado da sua divisao foi {divisao}")
          else:
              print("Operação Invalida")
          print("-"* 100)   
                    
     except ValueError:
         print("Voce nao digitou um numero")     
          
          
     
         
        
        
        
        
          



         
         
     
          

          
            
     
     
     
     
     
     
     
     
     
     
     
     
     
     
     
    
    
          
          

        
        
       

        
                


        
                

        
        
        




