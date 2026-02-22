# Lê o nome completo e remove espaços extras
nome = str(input('Qual é o seu nome completo? ')).strip()

# Verifica se "SILVA" existe em qualquer parte do nome (convertido para maiúsculas)
tem_silva = 'SILVA' in nome.upper()

print(f'Seu nome tem Silva? {tem_silva}')
