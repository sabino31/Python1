soma = cont = 0
while (num := int(input('Digite um valor (999 para parar): '))) != 999:
    soma += num
    cont += 1

print(f'A soma dos {cont} valores foi {soma}!')
