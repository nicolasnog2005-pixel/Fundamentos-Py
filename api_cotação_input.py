# Autor: Nicolas Nogueira Dias
# Projeto: Cotação em R$
 
# #Requisição HTTP - GET
import requests

# Entrada de dados
reais = float(input('Digite o valor em Reais'))

# #Acesso a URL
url = f'https://economia.awesomeapi.com.br/last/USD-BRL'
resposta = requests.get(url)
dados = resposta.json()


# Variáveis das moedas
valor_dolar = dados ['USDBRL']['bid']


#Print 
print(f"Cotação atual do Dolar: {valor_dolar}")


# conversão
dolares = reais / float(valor_dolar)
print(f'R${reais} equivalem a U$ {dolares:.2f}')