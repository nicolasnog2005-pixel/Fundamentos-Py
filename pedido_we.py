# E-commerce básico com Streamlit
# Autor: Nilton Barros

import streamlit as st

# Configuração da página
st.set_page_config(page_title="Minha Loja", page_icon="🛒")

st.title("🛒 Minha Loja Virtual")
st.write("Escolha seus produtos e monte seu pedido!")

# Lista de produtos (tuplas: nome e preço)
produtos = [
    ("Notebook", 2500.00),
    ("Mouse", 80.00),
    ("Teclado", 150.00),
    ("Monitor", 900.00)
]

# Lista que armazena os produtos do pedido
if "pedido" not in st.session_state:
    st.session_state.pedido = []

# Exibir produtos disponíveis
st.subheader("📦 Produtos disponíveis")

for i, produto in enumerate(produtos, start=1):
    st.write(f"**{i} - {produto[0]}** | R$ {produto[1]:.2f}")

# Selecionar produto
opcao = st.selectbox(
    "Selecione um produto:",
    range(len(produtos)),
    format_func=lambda i: produtos[i][0]
)

# Botão para adicionar produto
if st.button("➕ Adicionar ao pedido"):
    st.session_state.pedido.append(produtos[opcao])
    st.success("Produto adicionado!")

# Exibir pedido
st.divider()
st.subheader("🛍️ Meu pedido")

if st.session_state.pedido:

    # Percorrer os produtos do pedido
    for i, produto in enumerate(st.session_state.pedido, start=1):

        col1, col2 = st.columns([3, 1])

        # Mostrar nome e preço
        col1.write(f"{i} - {produto[0]} | R$ {produto[1]:.2f}")

        # Botão para excluir produto
        if col2.button("🗑️ Excluir", key=f"excluir_{i}"):
            del st.session_state.pedido[i - 1]
            st.rerun()

    # Calcular o total do pedido
    total = sum(produto[1] for produto in st.session_state.pedido)

    st.divider()
    st.subheader(f"💰 Total: R$ {total:.2f}")

    # Finalizar pedido
    if st.button("✅ Finalizar pedido"):
        st.success("Pedido finalizado com sucesso!")

        st.write("### 🧾 Resumo da compra")

        for produto in st.session_state.pedido:
            st.write(f"- {produto[0]} | R$ {produto[1]:.2f}")

        st.write(f"**Total pago: R$ {total:.2f}**")

        # Limpar o pedido após finalizar
        st.session_state.pedido = []

else:
    st.info("Seu pedido está vazio!")