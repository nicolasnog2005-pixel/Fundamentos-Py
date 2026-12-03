# Autor: Nilton
#Projeto: Dicionário

escola = {
    #chave: valor
    "salas":"salas_12",
    "localização":"P19",
    "qtd_lugares":"17",
    "caracteristica":"ti" 
    }
# acessando dados de um dicionário
print(f'Salas disponível: {escola["salas"]}')

# adicionando item no dicionário
escola['iluminacao']="led"
print(f'Iluminação da sala{escola['iluminacao']}')