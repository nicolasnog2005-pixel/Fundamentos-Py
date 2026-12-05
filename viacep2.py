# Nicolas: Nogueira
# Pojeto: Interface Gráfica CEP

# streamlit
import streamlit as st
import requests

# título
st.title("Cálculo de CEP")


# entrada de dados 
cep = st.text_input("Digite seu cep")





# botão
if st.button("Calcular CEP"):
    url = f'https://viacep.com.br/ws/{cep}/json/'
    resposta = requests.get(url)
    dados = resposta.json()

    st.success(f"sua rua é {dados['logradouro']}")
    