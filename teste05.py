import math

# Entrada de dados
a = float(input('Digite o valor de a (acompanha x²): '))
b = float(input('Digite o valor de b (acompanha x): '))
c = float(input('Digite o valor de c (termo sozinho): '))

# Cálculo do Delta
delta = b**2 - 4*a*c

print(f'\nO valor de delta é: {delta}')

if delta < 0:
    print('Esta equação não possui raízes reais.')
elif a == 0:
    print('Se "a" é zero, não é uma função do segundo grau!')
else:
    # Cálculo das raízes
    x1 = (-b + math.sqrt(delta)) / (2*a)
    x2 = (-b - math.sqrt(delta)) / (2*a)
    
    print(f'A raiz x1 é: {x1:.2f}')
    print(f'A raiz x2 é: {x2:.2f}')
