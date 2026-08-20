import json

lista_tarefas = []
lista_desfazer = []

caminho_arquivo = "lista tarefas.json"

def listar(lista_tarefas):
    print("Tarefas: \n")
    for item in lista_tarefas:
        print(item)
        

def desfazer(lista_tarefas, lista_desfazer):
    item_removido = lista_tarefas.pop()
    listar(lista_tarefas)
    lista_desfazer.append(item_removido)
   



def refazer(lista_tarefas, lista_desfazer):
    item_refeito = lista_desfazer.pop()
    lista_tarefas.append(item_refeito)
    listar(lista_tarefas)
    



def adicionar(lista_tarefas, tarefa):
    lista_tarefas.append(tarefa)
    listar(lista_tarefas)

def salvar(caminho_arquivo, lista_tarefas):
    with open(caminho_arquivo, "w", encoding="utf8") as arquivo:
        json.dump(
            lista_tarefas,
            arquivo,
            ensure_ascii=False,
            indent=2
        )

def ler(caminho_arquivo):
    try:
        with open(caminho_arquivo, "r", encoding="utf8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        print("O arquivo não existe, a lista está vaiza")
        return []
        
   
lista_tarefas = ler(caminho_arquivo)

while True:
    print()
    print("Comandos: listar, desfazer, refazer, salvar")
    resposta = input("Digite uma tarefa ou um comando: ")
    print()

    if resposta == "listar":
        if lista_tarefas == []:
            print("A lista está vazia")
        else:
            listar(lista_tarefas)

    elif resposta == "desfazer":
        if lista_tarefas == []:
            print("A lista esta vazia")
        else:
            desfazer(lista_tarefas, lista_desfazer)
    
    elif resposta == "refazer":
        if lista_tarefas == []:
            print("A lista está vazia")
        else:
            refazer(lista_tarefas, lista_desfazer)
    
    elif resposta == "salvar":
        if lista_tarefas == []:
            print("A lista está vazia")
        else:
            salvar(caminho_arquivo,lista_tarefas)
            break
    
    else:
        adicionar(lista_tarefas, resposta)

    



