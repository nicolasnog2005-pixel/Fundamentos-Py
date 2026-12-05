# Autor: Nicolas Nogueira Dias
# Projeto: Cotação em R$
 
# #Requisição HTTP - GET
import requests


# #Acesso a URL
url = f'https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL'
resposta = requests.get(url)
dados = resposta.json()


# Variáveis das moedas
valor_dolar = dados ['USDBRL']['bid']
valor_euro = dados ['EURBRL']['bid']
valor_bitcoin = dados ['BTCBRL']['bid']


# #Print 
print(f"Cotação do Dolar: {valor_dolar}")
print(f"Cotação do Euro: {valor_euro}")
print(f"Cotação do Bitcoin: {valor_bitcoin}")