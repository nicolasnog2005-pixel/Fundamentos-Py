# Autor: Nicolas Nogueira
# Projeto: Calcular fatorial de 6!
 
num = int(input('Informe o número desejado: '))
fatorial = 1

for i in range(1,num+1):
    fatorial = fatorial*i
    print(f'O fatorial é {fatorial}')