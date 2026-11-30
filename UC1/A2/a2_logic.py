num_1 = 1
num_2 = 3
num_3 = 5

pre = " | "

resultado = str(num_1 < num_2 and num_1<num_3)
resultado = resultado + pre + str(num_1 < num_2 and num_1>num_3)
resultado = resultado + pre + str(num_1 > num_2 or num_1<num_3)
resultado = resultado + pre + str(num_1 > num_2 or num_1>num_3)
resultado = resultado + pre + str(not num_1 > num_2)

print(resultado)

print('\n' + '*'*50 + '\n')

name ='Maria' 
age = 18
nota = 7.5
status = "aprovado"

print(type(name))
print(type(age))
print(type(nota))
print(type(status))

print('\n' + '*'*50 + '\n')

# Idade > 18 & nota >= 7
print(f'Maior de 18 anos e nota maior ou igual a 7:', (age > 18 and nota >= 7))

# Idade >= 18 e nota >= 8
print('Maior ou igual a 18 anos e nota maior ou igual a 8: '+ str(age>=18 and nota >= 8))

#nome = Maria e status = aprovado
print('Seu nome e Maria e voce esta aprovada: ' + str(name == 'Maria' and status == 'aprovado'))

print('\n' + '*'*50 + '\n')
#Condicionais
if age >= 18:
    print(f'{name} e adulto.')
else:
    print(f'{name} e menor de idade.')

print('\n' + '*'*50 + '\n')
#Validasao de idade

age = int(input('Quantos anos voce tem? '))

print("")

if age >= 18:
    print(f'Voce e adulto.')
else:
    print(f'Voce e menor de idade.')

print('\n' + '*'*50 + '\n')

nota_al = float(input("Qual a sua nota: "))
print('')
user = input("Qual o seu nome: ")

if nota_al >= nota and user == name:
    print('Voce pode participardo curso, Aprovado!')
else:
    print("Voce nao pode participar do curso")

print('-'*10)

if nota_al >= nota or user == name:
    print('Voce pode participardo curso, Aprovado!')
else:
    print("Voce nao pode participar do curso")
