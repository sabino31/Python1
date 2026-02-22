# Lê o nome completo e remove espaços desnecessários no início e fim
nome_completo = str(input('Digite seu nome completo: ')).strip()

# Divide o nome em uma lista de palavras usando o espaço como separador
nome_lista = nome_completo.split()

print(f'Muito prazer em te conhecer!')

# O primeiro nome é sempre o índice 0
print(f'Seu primeiro nome é {nome_lista[0]}')

# O último nome pode ser acessado pelo índice -1 (que pega o último item da lista)
print(f'Seu último nome é {nome_lista[-1]}')
