# Autor: Nicolas Nogueira
# Projeto: Calcular fatorial de 6!
 
fatorial = int(input('Informe o número desejado: '))
i = 1

while fatorial > 0:
    i=i * fatorial
    fatorial=fatorial - 1
    # print(f'A variável fatorial vale; {fatorial} e o fatorial é {i}' )
    print(f'O valor da fatorial é {i}')
