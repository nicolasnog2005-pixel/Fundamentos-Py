
import streamlit as st
import re
import pandas as pd
from datetime import datetime
from collections import Counter

# ==========================================
# CONFIGURAÇÃO
# ==========================================

st.set_page_config(
    page_title="Web Security Analyzer",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ WEB SECURITY ANALYZER")
st.caption("Analisador estático de vulnerabilidades e exposição de dados críticos")

st.divider()

# ==========================================
# REGRAS DE DETECÇÃO
# ==========================================

REGRAS = [
    {
        "categoria": "Usuário exposto",
        "padrao": r"""(?i)\b(USERNAME|USER_NAME|USER|LOGIN|USUARIO|USUÁRIO)\b\s*[:=]\s*['"]([^'"]+)['"]""",
        "risco": "Médio",
        "descricao": "Possível identificação de usuário exposta."
    },
    {
        "categoria": "Senha exposta",
        "padrao": r"""(?i)\b(PASSWORD|PASSWD|USER_PASSWORD|SENHA|PWD|DB_PASSWORD)\b\s*[:=]\s*['"]([^'"]+)['"]""",
        "risco": "Crítico",
        "descricao": "Possível senha armazenada diretamente no código."
    },
    {
        "categoria": "API Key exposta",
        "padrao": r"""(?i)\b(API_KEY|APIKEY|API_SECRET)\b\s*[:=]\s*['"]([^'"]+)['"]""",
        "risco": "Crítico",
        "descricao": "Possível chave de API exposta."
    },
    {
        "categoria": "Token exposto",
        "padrao": r"""(?i)\b(ACCESS_TOKEN|AUTH_TOKEN|BEARER_TOKEN|JWT_TOKEN)\b\s*[:=]\s*['"]([^'"]+)['"]""",
        "risco": "Crítico",
        "descricao": "Possível token de autenticação exposto."
    },
    {
        "categoria": "Secret Key",
        "padrao": r"""(?i)\b(SECRET_KEY|CLIENT_SECRET|APP_SECRET)\b\s*[:=]\s*['"]([^'"]+)['"]""",
        "risco": "Crítico",
        "descricao": "Chave secreta possivelmente exposta."
    },
    {
        "categoria": "Credencial de banco de dados",
        "padrao": r"""(?i)\b(DB_USER|DATABASE_USER|DB_USERNAME)\b\s*[:=]\s*['"]([^'"]+)['"]""",
        "risco": "Alto",
        "descricao": "Possível usuário de banco de dados exposto."
    },
    {
        "categoria": "Conexão com credenciais",
        "padrao": r"""(?i)(mysql|postgres|postgresql|mongodb)://[^/\s'"<>:]+:[^@\s'"<>]+@[^/\s'"<>]+""",
        "risco": "Crítico",
        "descricao": "String de conexão contendo usuário e senha."
    },
    {
        "categoria": "Chave privada",
        "padrao": r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
        "risco": "Crítico",
        "descricao": "Possível chave privada incorporada ao código."
    },
    {
        "categoria": "AWS Access Key",
        "padrao": r"\bAKIA[0-9A-Z]{16}\b",
        "risco": "Crítico",
        "descricao": "Possível identificador de credencial AWS."
    },
    {
        "categoria": "Possível senha genérica",
        "padrao": r"""(?i)\b(password|senha|passwd|pwd)\b\s*[:=]\s*['"][^'"]{4,}['"]""",
        "risco": "Crítico",
        "descricao": "Possível atribuição de senha em texto simples."
    },
    {
        "categoria": "Uso de eval()",
        "padrao": r"\beval\s*\(",
        "risco": "Alto",
        "descricao": "Execução dinâmica de código."
    },
    {
        "categoria": "Possível XSS - innerHTML",
        "padrao": r"\.innerHTML\s*=",
        "risco": "Alto",
        "descricao": "Inserção de conteúdo HTML potencialmente inseguro."
    },
    {
        "categoria": "document.write()",
        "padrao": r"document\.write\s*\(",
        "risco": "Alto",
        "descricao": "Inserção dinâmica de conteúdo no documento."
    },
    {
        "categoria": "URL HTTP",
        "padrao": r"""http://[^\s"'<>]+""",
        "risco": "Médio",
        "descricao": "Referência a recurso sem HTTPS."
    },
    {
        "categoria": "JavaScript inline",
        "padrao": r"""(?i)\bon[a-z]+\s*=""",
        "risco": "Médio",
        "descricao": "Manipulador JavaScript diretamente no HTML."
    },
    {
        "categoria": "Iframe sem sandbox",
        "padrao": r"""(?is)<iframe\b(?![^>]*\bsandbox\b)[^>]*>""",
        "risco": "Médio",
        "descricao": "Iframe sem restrição explícita por sandbox."
    },
    {
        "categoria": "Armazenamento de dados",
        "padrao": r"localStorage\.setItem\s*\(",
        "risco": "Baixo",
        "descricao": "Armazenamento persistente no navegador."
    },
    {
        "categoria": "E-mail exposto",
        "padrao": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "risco": "Baixo",
        "descricao": "Endereço de e-mail encontrado no código."
    },
    {
        "categoria": "Possível endereço IP interno",
        "padrao": r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b",
        "risco": "Baixo",
        "descricao": "Endereço IP privado identificado."
    }
]

# ==========================================
# MASCARAMENTO DE INFORMAÇÕES SENSÍVEIS
# ==========================================

def mascarar(texto):
    texto = str(texto)

    # Ocultar conteúdo entre aspas em atribuições sensíveis
    texto = re.sub(
        r"""(?i)((?:PASSWORD|PASSWD|SENHA|PWD|USER_PASSWORD|API_KEY|APIKEY|API_SECRET|SECRET_KEY|CLIENT_SECRET|ACCESS_TOKEN|AUTH_TOKEN|BEARER_TOKEN|JWT_TOKEN|DB_PASSWORD)\s*[:=]\s*['"])[^'"]*(['"])""",
        r"\1********\2",
        texto
    )

    # Mascarar credenciais em URLs
    texto = re.sub(
        r"(://[^:/@\s]+:)[^@\s]+(@)",
        r"\1********\2",
        texto
    )

    # Mascarar conteúdo de chaves privadas
    if "PRIVATE KEY" in texto:
        texto = "-----BEGIN PRIVATE KEY----- [CONTEÚDO OCULTO]"

    # Mascarar tokens AWS
    texto = re.sub(r"\bAKIA[0-9A-Z]{16}\b", "AKIA****************", texto)

    return texto[:300]


# ==========================================
# MOTOR DE ANÁLISE
# ==========================================

def analisar_codigo(codigo, nome_arquivo):

    resultados = []
    linhas = codigo.splitlines()

    for regra in REGRAS:

        for numero, linha in enumerate(linhas, start=1):

            encontrados = re.finditer(
                regra["padrao"],
                linha,
                re.IGNORECASE
            )

            for ocorrencia in encontrados:

                evidencia = mascarar(
                    ocorrencia.group(0)
                )

                resultados.append({
                    "Arquivo": nome_arquivo,
                    "Linha": numero,
                    "Categoria": regra["categoria"],
                    "Criticidade": regra["risco"],
                    "Evidência": evidencia,
                    "Descrição": regra["descricao"],
                    "Recomendação": (
                        "Remova a informação sensível do código. "
                        "Utilize variáveis de ambiente ou um "
                        "gerenciador seguro de segredos."
                        if regra["risco"] == "Crítico"
                        else "Revise o contexto e aplique as "
                        "recomendações de segurança correspondentes."
                    )
                })

    # Detecção adicional de ausência de DOCTYPE

    if nome_arquivo.lower().endswith(".html"):

        if not re.search(r"<!doctype\s+html", codigo, re.I):

            resultados.append({
                "Arquivo": nome_arquivo,
                "Linha": 1,
                "Categoria": "DOCTYPE ausente",
                "Criticidade": "Baixo",
                "Evidência": "DOCTYPE não localizado",
                "Descrição": "Declaração DOCTYPE não identificada.",
                "Recomendação": "Adicione <!DOCTYPE html>."
            })

    return resultados


# ==========================================
# INTERFACE
# ==========================================

col_esquerda, col_direita = st.columns(
    [1, 2.5],
    gap="large"
)

with col_esquerda:

    st.subheader("📁 Arquivo para análise")

    arquivo = st.file_uploader(
        "Escolha o arquivo",
        type=["txt", "html", "css", "js"]
    )

    st.caption("Formatos: TXT, HTML, CSS e JS")
    st.caption("Tamanho máximo: 2 MB")

    if arquivo:

        st.success("Arquivo carregado")

        st.write("**Nome:**", arquivo.name)
        st.write("**Tamanho:**", f"{arquivo.size / 1024:.2f} KB")

        executar = st.button(
            "🔍 ANALISAR SEGURANÇA",
            type="primary",
            use_container_width=True
        )

    else:
        executar = False
        st.info("Selecione um arquivo para começar.")

    st.divider()

    st.markdown("### Categorias monitoradas")

    st.write("🔐 Usuários e senhas")
    st.write("🔑 API Keys e Tokens")
    st.write("🗄️ Banco de dados")
    st.write("🔒 Chaves privadas")
    st.write("🌐 URLs e IPs")
    st.write("⚠️ Vulnerabilidades de código")


# ==========================================
# PROCESSAMENTO
# ==========================================

if executar and arquivo:

    if arquivo.size > 2 * 1024 * 1024:

        st.error("Arquivo excede o limite de 2 MB.")

    else:

        try:

            codigo = arquivo.getvalue().decode("utf-8-sig")

            resultados = analisar_codigo(
                codigo,
                arquivo.name
            )

            st.session_state["resultados"] = resultados
            st.session_state["arquivo_analisado"] = arquivo.name
            st.session_state["data_analise"] = datetime.now()

        except UnicodeDecodeError:

            st.error("Arquivo inválido. Utilize codificação UTF-8.")


# ==========================================
# RELATÓRIO À DIREITA
# ==========================================

with col_direita:

    st.subheader("📊 Relatório de Segurança")

    if "resultados" in st.session_state:

        resultados = st.session_state["resultados"]

        df = pd.DataFrame(resultados)

        # Indicadores

        contagem = Counter(
            item["Criticidade"] for item in resultados
        )

        m1, m2, m3, m4 = st.columns(4)

        m1.metric("Total", len(resultados))
        m2.metric("Crítico", contagem["Crítico"])
        m3.metric("Alto", contagem["Alto"])
        m4.metric("Médio", contagem["Médio"])

        st.divider()

        # ==================================
        # FILTROS
        # ==================================

        st.markdown("### 🔎 Filtros")

        f1, f2 = st.columns(2)

        with f1:

            categorias = sorted(
                df["Categoria"].unique()
            ) if not df.empty else []

            filtro_categoria = st.multiselect(
                "Categoria",
                categorias,
                default=categorias
            )

        with f2:

            criticidades = [
                "Crítico", "Alto", "Médio", "Baixo"
            ]

            filtro_risco = st.multiselect(
                "Criticidade",
                criticidades,
                default=criticidades
            )

        # ==================================
        # TABELA PRINCIPAL
        # ==================================

        st.markdown("### 🚨 Vulnerabilidades identificadas")

        if not df.empty:

            filtrado = df[
                df["Categoria"].isin(filtro_categoria)
                & df["Criticidade"].isin(filtro_risco)
            ]

            st.dataframe(
                filtrado,
                use_container_width=True,
                hide_index=True,
                height=450,
                column_config={
                    "Criticidade": st.column_config.TextColumn(
                        "Criticidade",
                        help="Nível de risco identificado"
                    ),
                    "Linha": st.column_config.NumberColumn(
                        "Linha",
                        format="%d"
                    ),
                    "Evidência": st.column_config.TextColumn(
                        "Evidência (mascarada)",
                        width="medium"
                    ),
                    "Recomendação": st.column_config.TextColumn(
                        "Correção recomendada",
                        width="large"
                    )
                }
            )

            st.warning(
                "Atenção: as evidências são mascaradas para "
                "evitar a exposição de credenciais no relatório."
            )

        else:

            st.success(
                "Nenhum padrão monitorado foi identificado."
            )

        st.divider()

        # ==================================
        # RESUMO POR CATEGORIA
        # ==================================

        st.markdown("### 📋 Resumo por categoria")

        if not df.empty:

            resumo = (
                df.groupby(["Categoria", "Criticidade"])
                .size()
                .reset_index(name="Quantidade")
            )

            st.dataframe(
                resumo,
                use_container_width=True,
                hide_index=True
            )

        # ==================================
        # BOAS PRÁTICAS
        # ==================================

        st.markdown("### ✅ Boas práticas recomendadas")

        boas_praticas = [
            "Nunca armazenar senhas diretamente no código.",
            "Não publicar API Keys e tokens.",
            "Utilizar variáveis de ambiente.",
            "Armazenar segredos em cofres apropriados.",
            "Utilizar HTTPS em todas as conexões.",
            "Implementar Content Security Policy.",
            "Validar e sanitizar entradas de usuários.",
            "Evitar inserção insegura de HTML.",
            "Não armazenar tokens sensíveis no localStorage.",
            "Revisar permissões de acesso aos arquivos."
        ]

        for pratica in boas_praticas:
            st.write("☑️", pratica)

        st.divider()

        # ==================================
        # EXPORTAÇÃO
        # ==================================

        st.markdown("### 📥 Exportar resultados")

        c1, c2 = st.columns(2)

        with c1:

            st.download_button(
                "📊 Baixar CSV",
                data=df.to_csv(
                    index=False,
                    sep=";",
                    encoding="utf-8-sig"
                ),
                file_name="vulnerabilidades.csv",
                mime="text/csv",
                use_container_width=True
            )

        with c2:

            relatorio = f"""
RELATÓRIO DE SEGURANÇA WEB
==================================

Arquivo: {st.session_state['arquivo_analisado']}
Data: {st.session_state['data_analise']}

TOTAL DE OCORRÊNCIAS: {len(resultados)}

CRÍTICO: {contagem['Crítico']}
ALTO: {contagem['Alto']}
MÉDIO: {contagem['Médio']}
BAIXO: {contagem['Baixo']}

VULNERABILIDADES:
==================================

{df.to_string(index=False)}

OBSERVAÇÃO:
Análise estática baseada em padrões.
As ocorrências devem ser validadas tecnicamente.
As evidências foram mascaradas.
"""

            st.download_button(
                "📄 Baixar relatório TXT",
                data=relatorio.encode("utf-8"),
                file_name="relatorio_seguranca.txt",
                mime="text/plain",
                use_container_width=True
            )

    else:

        st.info(
            "Selecione um arquivo à esquerda e clique em "
            "ANALISAR SEGURANÇA para visualizar os resultados."
        )
