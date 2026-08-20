dados_brutos = [
    0, '', '  python  ', None, [], '  PYTHON  ', 
    {'id': 1}, '  pyThon  ', False, 'java', '  '
]

metodo_limpeza = 'strip'

linguagens_limpas = {getattr(dados, metodo_limpeza)().upper() for dados in dados_brutos if isinstance(dados, str) and dados.strip() }

iterador = iter(linguagens_limpas)

print("A primeira linguagem é: ",next(iterador))
print("A segunda linguagem é: ",next(iterador))