lista_de_mercado = []


while True:
    try:
        opcoes = input("Selecione uma opção: [i]nserir, [a]pagar, [l]istar e f[inalizar]: ")
        
        
        
        if opcoes == "i":
            item_adicionado = input("Valor: ")
            lista_de_mercado.append(item_adicionado)
            for indice, item in enumerate(lista_de_mercado):
                print(indice, item)
                
            
            
        elif opcoes == "a":
            item_removido = input("Digite o indice que voce deseja excluir ")
            item_removido_int = int(item_removido)
            if item_removido_int >= 0 and  item_removido_int < len(lista_de_mercado):
                lista_de_mercado.pop(item_removido_int)
               
            else:
                print("Esse indice(item) nao esta disponivel para ser apagado")
                
            
            
                
            
            
        elif opcoes == "l":
            if lista_de_mercado == []:
                print("A lista esta vazia")
            else:
                for indice, item in enumerate(lista_de_mercado):
                    print(indice, item)
        
        elif opcoes == "f":
            print("Lista finalizada")
            break
            
        
            
        
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    except ValueError:
        print ("Voce nao digitou uma opção valida")
        
        
print(lista_de_mercado)    
        
        
