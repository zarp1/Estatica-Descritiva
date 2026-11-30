#Preso do prato principal
price = float(input('Qual o preço do prato principal: '))

#Quantidade de pratos da mesa
num = int(input('Quantos pratos essa mesa pediu: '))

#Taxa de serviso (10%)
conta = (price * num) *  1.1

print(f'O valor final da conta e {conta}')