salario_velho = float(input('Qual é o salário do Funcionário? R$ '))
print('O salário atual é: R$ {:.2f}.'.format(salario_velho))

porcentagem = float(input('Qual a porcentagem do aumento a ser aplicado? '))
print('A porcentagem escolhida é: {:.2f} '.format(porcentagem))

aumento = salario_velho * porcentagem / 100

salario_aumento = salario_velho + aumento

print('O salário com o aumento de {:.2f}% será: R$ {:.2f}.'.format(porcentagem, salario_aumento))
