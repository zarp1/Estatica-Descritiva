#Calcule as lampadas por comodo 

#inputs
watts_used = float(input("As lampadas que serao usadas sao de quantos watts? "))
print("")
l = float(input('Qual a lagura (metros) do comodo? '))
print("")
c = float(input('Qual a comprimento (metros) do comodo? '))

if l <= 0 or c <= 0 or watts_used <= 0:
    print('\nErro: Todos valores devem ser maior que 0. Por favor digitem alores numericos validos.\n')
    raise 
    
area = l*c

#3w por 1m^2
#1 lampada por 3m^2
if area >= 3:
    bocais = area//3
else:
    bocais = 1

watts_total = area*3
lampadas = watts_total//watts_total

if watts_total%watts_total > 0:
    lampadas += 1

print(f'''
===== Relato de Iluminasao ====
Dimemsoes do comodo: {l:.2f}M X {c:.2f}M
Area total: {area:.2f}M^2
Potencia nessessaria: {watts_total:.2f}w
Potencia da lampada adotada: {watts_used:.2f}w
Numero de lampadas adotaveis: {lampadas}
''')

if lampadas > (area//3):
    print(f'''Numero de lampas exede limite fiso (1 bocal a acada 3m^2)
    Numero de bocais: {bocais}
Recomendasao: Para iluminar este comodo use {bocais} lampadas de {watts_total//bocais} watts.
    ''')

