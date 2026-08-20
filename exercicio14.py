cpf_original = "539.654.028-11"
peso_um = 10
soma_um = 0
peso_dois = 11
soma_dois = 0

cpf_sem_ponto = cpf_original.replace(".", "",)
cpf_sem_traco = cpf_sem_ponto.replace("-", "",)

cpf_formatado =  cpf_sem_traco
#print(cpf_formatado) 

if len(cpf_formatado) != 11:
    print("A quantidade de numeros do seu CPF nao esta valida")
else:
    print("A quantida de numeros do seu Cpf esta valida")
    
cpf_fatiado_primeiro_digito = cpf_formatado[0:9:] 


for digito in cpf_fatiado_primeiro_digito:
    digito_int_um = int(digito)
    calculo_validacao_primeiro_digito = digito_int_um * peso_um
    peso_um -= 1
    soma_um += calculo_validacao_primeiro_digito
    
 

calculo_resto_primeiro_digito = soma_um * 10 % 11    

if calculo_resto_primeiro_digito > 9:
    calculo_resto_primeiro_digito = 0

    
    
primeiro_digito = cpf_formatado[9]
primeiro_digito_int = int(primeiro_digito)


    
cpf_fatiado_segundo_digito = cpf_formatado[0:10]

for digito in cpf_fatiado_segundo_digito:
    digito_int_dois = int(digito)
    calculo_validacao_segundo_digito = digito_int_dois * peso_dois
    peso_dois -= 1
    soma_dois += calculo_validacao_segundo_digito
    
calculo_resto_segundo_digito = soma_dois * 10 % 11

if calculo_resto_segundo_digito > 9:
    calculo_resto_segundo_digito = 0
    
segundo_digito = cpf_formatado[10]
segundo_digito_int = int(segundo_digito)

if calculo_resto_primeiro_digito == primeiro_digito_int and calculo_resto_segundo_digito == segundo_digito_int:
    print("Seu cpf é valido")
else:
    print("Seu cpf nao esta valido")       