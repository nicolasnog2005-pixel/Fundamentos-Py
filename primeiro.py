# Projeto: IMC
#Autor: Nicolas Nogueira Dias 
nome = input('Digite seu nome: ')
peso = float(input('Digite seu peso'))
altura  = float (input('Digite sua altura'))
imc = peso / (altura * altura)

print("Seu imc é:", imc)
print (f'Senhor (a) {nome} Seu imc é:{imc:.2f}')
if imc < 18.5: 
    print('Abaixo do peso normal')
elif imc <= 24.9:
    print('Peso normal')
elif imc <= 29.9:
    print('Sobrepeso')
elif imc <= 34.9:
    print('Obesidade I')
elif imc <= 39.9:
    print('Obesidade II')
else:
    print('Obesidade III')