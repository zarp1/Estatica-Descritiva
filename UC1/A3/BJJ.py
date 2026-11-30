name = input('Qual o seu nome? ')

age = int(input(f'Quantos anos voce tem {name}? '))

msg = f"{name}, a sua categoria e "

if age > 60:
    msg += 'Senior'
elif age > 30:
    msg +='Master'
elif age > 17:
    msg += 'Adulto'
else:
    msg += 'Junior'


print(msg)