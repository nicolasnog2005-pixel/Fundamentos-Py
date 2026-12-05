# Autor: Nicolas Nogueira Dias 
# Projeto: E-commerce básico

# Lista de produtos 
produtos = [
    #tupla de produtos
    #   0         1
    ('iphone', 10000.00),
    ('samsung', 1500.00),
    ('película', 100.00),
    ('capinha', 80.00)
]

pedido = []

# Mostrar produtos
def mostrar_produtos():
    for i, produto in enumerate (produtos):
        print(f'{i+1} - {produto[0]} - R$ {produto[1]}')



# Adicionar produtos
def adicionar():
    mostrar_produtos()
    codigo = int(input('Digite o número do prooduto: ')) -1

    if 0<= codigo < len(produtos):
        pedido.append(produtos[codigo])
    else: 
        print('Produto inválido')




    # Excluir produto
def excluir():
    mostrar_pedido()
    codigo = int(input('Digite o número do prooduto: ')) - 1
        
    if 0<= codigo < len(pedido):
        pedido.pop(codigo)
    else: 
        print('Produto inválido')





    # mostrar pedido
def mostrar_pedido():
    total = 0
    for i, produto in enumerate (pedido):
        print(f'{i+1} - {produto[0]} - R$ {produto[1]}')
    total += produto[1]




    print(f'Total: R${total:.2f}')


# Menu principal
while True:
    print('\n ==== LOJA VIRTUAL ====')
    print('1 - Ver produtos')
    print('2 - Adicionar produto')
    print('3 - Excluir produto')
    print('4 - Ver pedido')
    print('5 - Finalizar pedido')
    print('0 - Sair')

    opcao=input('Escolha a opção desejada')

    if opcao == "1":
        mostrar_produtos()
    elif opcao == "2":
        adicionar()
    elif opcao == "3":
        excluir()
    elif opcao == "4":
        mostrar_pedido()
    elif opcao == "5":
        print('==== PEDIDO FINALIZADO ====')
        mostrar_pedido()
        break
    elif opcao == "0":
        print('Saindo da loja')
        break
    else:
        print('Opção Inválida')
