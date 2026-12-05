# Autor: Nilton Barro
# Projeto: Uso de dicionário no consume de API
 
# #Requisição HTTP - GET
import requests

# #Input de dados do CEP
cep = input('Insira seu CEP(somente números): ') 

# #Acesso a URL
url = f'https://viacep.com.br/ws/{cep}/json/'
resposta = requests.get(url)
dados = resposta.json()

# #Print 
print(f"Logradouro: {dados['logradouro']}")
print(f"Bairro: {dados['bairro']}")
print(f"Localidade: {dados['localidade']}")
print(f"Estado: {dados['uf']}")






