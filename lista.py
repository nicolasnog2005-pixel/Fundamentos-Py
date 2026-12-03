# Autor: Nicolas Nogueira
# Projeto: Listas

# Listas de desejos
#               0          1       2       3 
desejos = ['dinheiro', 'carro', 'ps5', 'viagem' ]
print(desejos)

#adicionar um item na lista 
desejos.append('mac')
print(desejos)

#alterar um conteúdo de uma posição
#mudar o carro para bmw

desejos[1]='bmw'
print(desejos)

# Deletar um item da lista 
# Excluir bmw

del desejos[1]
print(desejos)

# Inserir um novo desejo na posição 1
#

desejos.insert(1,'dodge')
print(desejos)

# Ordenar lista
desejos.sort()
print(desejos)