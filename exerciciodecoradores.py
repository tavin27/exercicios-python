
def registrar_log(nivel="INFO"):
    def decorador(func):
        def wrapper(*args, **kwargs):
            print(f"[{nivel}] Executando a função '{func.__name__}'com args: {args} e kwargs {kwargs}")

            resultado = func(*args, **kwargs)

            print(f"[{nivel}] Função '{func.__name__}' finalizada. Resultado: {resultado}")

            return resultado
        return wrapper 
    return decorador 

@registrar_log(nivel="INFO")
def soma(x,y):
    return x + y

@registrar_log(nivel="WARNING")
def criar_usuario(nome, perfil="cliente"):
    return f"Usuario: {nome} e atribuido com perfil: {perfil}"

soma(5, 10)
criar_usuario("Maria", perfil="Admin")