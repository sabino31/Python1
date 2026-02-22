# Lendo a frase e tratando espaços extras nas extremidades
frase = str(input('Digite uma frase: ')).strip().upper()

# 1. Quantas vezes aparece a letra "A"
# O count() conta as ocorrências
print(f'A letra "A" aparece {frase.count("A")} vezes na frase.')

# 2. Em que posição ela aparece a primeira vez
# O find() busca da esquerda para a direita. Somamos 1 pois o Python começa no 0.
print(f'A primeira letra "A" apareceu na posição {frase.find("A") + 1}.')

# 3. Em que posição ela aparece a última vez
# O rfind() busca da direita para a esquerda (reverse find).
print(f'A última letra "A" apareceu na posição {frase.rfind("A") + 1}.')
