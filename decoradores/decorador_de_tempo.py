import time

def medir_tempo(limite_segundos = 1.0):
    def decorador(func):
        def wrapper(*args, **kwargs):
            inicio = time.time()

            resultado = func(*args, **kwargs)

            fim = time.time()

            tempo_decorrido = fim - inicio

            if tempo_decorrido > limite_segundos:
               print(f"[AVISO] '{func.__name__}' estourou o limite ({limite_segundos}s)! Tempo: {tempo_decorrido:.4f}s")
            else:
                print(f"[OK] '{func.__name__}' executada dentro do limite. Tempo: {tempo_decorrido:.4f}s")

            return resultado
        return wrapper
    return decorador

@medir_tempo(limite_segundos=1.0)
def tarefa_demorada(tempo_espera):
    time.sleep(tempo_espera)
    return f" Tarefa concluida após {tempo_espera}"

print(tarefa_demorada(0.5))


print(tarefa_demorada(1.5))