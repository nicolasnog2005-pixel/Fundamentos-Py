# Autor: Nicolas Nogueira Dias
# Projeto: Consumode api com stramlit


# Importação das bibliotecas 
import streamlit as st
import requests

# Configuração da página 
st.title('Cotação Dólar')
st.write('💵 Consulte  cotação atual e converta reais em dólares 💵')

# Consulta a cotação do dólar 
url = f'https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL'
resposta = requests.get(url)
dados = resposta.json()

valor_dolar=float(dados['USDBRL']['bid'])

# Exibe a cotação 
st.metric('Cotação atual do dólar', f'R$ {valor_dolar:.2f}')

# Entrada do valor em reais 
reais = st.number_input('Digite o valor em R$ a ser covertido: ', 
                        min_value=0.0,
                        step=1.0)

# Conversão 
if st.button('Converter'):
    dolares = reais / valor_dolar
    st.success(f' O valor R${reais:.2f} equivale a U${dolares:.2f}')

