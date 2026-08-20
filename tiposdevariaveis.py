guarda_votos = 0

def criador_votacao(votos_p = 0, votos_l = 0 ):
    def registra_votacao(opcao):
        nonlocal votos_p, votos_l
        global guarda_votos

        if opcao == "P":
            votos_p += 1
            guarda_votos += 1
        elif opcao == "L":
            votos_l += 1
            guarda_votos += 1
        
        return f"Voto em {opcao} computado ! Paredão: {votos_p} | Lider: {votos_l} | Total Geral: {guarda_votos}"
    
    return registra_votacao


sessao_1 = criador_votacao()
sessao_2 = criador_votacao()

print("Votação sessao 1 ---")
print(sessao_1("P"))
print(sessao_1("P"))

print("Votação sessao 2---")
print(sessao_2("L"))
print(sessao_2("P"))

print("\n--- Voltando para sessao 1 ---")
print(sessao_1("L"))
    