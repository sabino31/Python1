# Lê o nome da cidade e remove espaços inúteis no início e fim
cidade = str(input('Em que cidade você nasceu? ')).strip()

# Analisa se os primeiros 5 caracteres (índice de 0 a 5) são "SANTO"
# O .upper() garante que o programa aceite "santo", "Santo ou "SANTO"
resultado = cidade[:5].upper() == 'SANTO'

print(f'A cidade começa com "SANTO"? {resultado}')
