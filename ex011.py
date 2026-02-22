#1. Lê o nome completo e remove espaços inúteis no início e fim
nome = str(input('Digite seu nome completo: ')).strip()
#.strip(): Remove espaços vazios acidentais que o usuário possa digitar antes ou depois do nome.
print('Analisando seu nome...')

#2. Nome com todas as letras maiúsculas
print(f'Seu nome em maiúsculas é: {nome.upper()}')

#3. Nome com todas as letras minúsculas
print(f'Seu nome em minúsculas é: {nome.lower()}')

#4. Quantas letras ao todo (sem considerar espaços)
#Subtraímos o total de caracteres pelo número de espaços encontrados
total_letras = len(nome) - nome.count(' ')
print(f'Seu nome tem ao todo {total_letras} letras')

#5. Quantas letras tem o primeiro nome
#Dividimos a string em uma lista e medimos o comprimento do primeiro item
primeiro_nome = nome.split()[0]
print(f'Seu primeiro nome é {primeiro_nome} e ele tem {len(primeiro_nome)} letras')
