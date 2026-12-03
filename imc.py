# Nicolas: Nogueira
# Pojeto: IMC

# streamlit
import streamlist as st

# título
st.title("Calculadora de IMC")


# entrada de dados 
peso = st.number_input("Digite seu peso")
altura = st.number_input("Digite sua altura")

# botão
if st.button("Calcular IMC"):
    imc = peso / (altura ** 2)
    st.success(f"seu imc é {imc}")

    # estrutura condicional
    if imc < 18.5: 
        st.warning('Abaixo do peso normal')
    elif imc <= 24.9:
        st.success('Peso normal')
    elif imc <= 29.9:
        st.warning('Sobrepeso')
    elif imc <= 34.9:
        st.warning('Obesidade I')
    elif imc <= 39.9:
        st.warning('Obesidade II')
    else:
        st.error('Obesidade III')

