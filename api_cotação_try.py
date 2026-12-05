# Autor: Nicolas Nogueira Dias
# Projeto: Cotação em R$
 

# requisição HTTP - GET
import requests

# Função para consultar a cotação do dólar
def consultar_dolar():
    url = f'https://economia.awesomeapi.com.br/last/USD-BRL'
    resposta = requests.get(url)
    resposta.raise_for_status()
    dados = resposta.json()   

    # variáveis das moedas
    valor_dolar = dados['USDBRL']['bid'] 

    return valor_dolar

# Função para converter reais em dólares
def converter_moeda(reais, valor_dolar):
    dolares = reais / float(valor_dolar)
    return dolares

try:
    # entrada de dados
    reais = float(input('Digite o valor em Reais: '))

    if reais < 0:
        print('Valor inválido. Digite valor positivo')
    else:
        valor_dolar = consultar_dolar()
        dolares = converter_moeda(reais, valor_dolar)

        print('\n------ COTAÇÃO DO DÓLAR ------')
        print(f"Cotação atual do dólar: {valor_dolar}")

        print('\n------ CONVERSÃO ------')
        print(f'R$ {reais:.2f} equivalem a U$ {dolares:.2f}')
except ValueError: 
    print('ERRO!! Digite um valor numérico válido!')
except requests.RequestsException:
    print('Erro: Não foi possível consultar a cotação do dolar!')

