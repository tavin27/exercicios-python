import pathlib
lista_tarefas = []
comando = "listar"

while True:
    print()
    print("Comandos: listar, desfazer, refazer")
    resposta = input("Digite uma tarefa ou um comando: ")
    print()

    if resposta not in ["listar", "desfazer", "refazer"]:
        lista_tarefas.append(resposta)
        print("Tarefas: \n")
        for item in lista_tarefas:
            print(item)
    
    elif resposta == "listar":
        if lista_tarefas == []:
            print("A lista está vazia")
        else:
            print("Tarefas: \n")
            for item in lista_tarefas:
                print(item)
    
    elif resposta == "desfazer":
        if lista_tarefas == []:
            print("A lista está vazia")
        else:
            item_desfazido = lista_tarefas.pop()
            print("Tarefas: \n")
            for item in lista_tarefas:
                print(item)
    
    elif resposta == "refazer":
        if lista_tarefas == []:
            print("A lista esta vazia")
        else:
            lista_tarefas.append(item_desfazido)
            print("Tarefas: \n")
            for item in lista_tarefas:
                print(item)

    


       
    



