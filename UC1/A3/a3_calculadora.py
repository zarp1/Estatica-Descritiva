#Pedir numeros
num1 = int(input('Digiti o seu primeiro numero inteiro: '))
num2 = int(input('Digiti o seu segundo numero inteiro: '))

#Selesao de operacao
print("""
Lista de operasoes:
1 - Adiçao
2 - Subtraçao
3 - Multiplicaçao
4 - Divisao
5 - Modulaçao
6 - Exponenciaçao
""")

op = int(input('Qual operçao voce deseja realisar: '))

if op == 1:
    print(f'O resultado da operação {num1} + {num2} e {num1+num2}.')
elif op == 2:
    print(f'O resultado da operação {num1} - {num2} = {num1-num2}')
elif op == 3:
    print(f'O resultado da operação {num1} * {num2} = {num1*num2}')
elif op == 4:
    if num2 == 0:
        print('\nDivisao por zero nao permitida.\n')
        raise
    print(f'O resultado da operação {num1} / {num2} = {num1/num2}')
elif op == 5:
    if num2 == 0:
        print('\nDivisao por zero nao permitida.\n')
        raise
    print(f'O resultado da operação {num1} // {num2} = {num1%num2}')
elif op == 6:
    print(f'O resultado da operação {num1}^{num2} = {num1**num2}')
else:
    print('Opção invalida.')

print("")