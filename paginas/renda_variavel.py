import streamlit as st
import plotly.express as px
from funcoes import (
    carregar_excel_por_url, normalizar_renda_variavel,
    formatar_datas_compra_venda,
    grafico_linha,  
    grafico_pizza,
    grafico_barras,
)


st.title("Renda Variável")

# Usa autenticação armazenada na Home
auth = st.session_state.get("auth")
if not auth:
    st.info("Acesse a Página Inicial e informe a senha para continuar.")
    st.stop()

pessoa = auth["pessoa"]
dados = auth["dados"]

# Carrega planilha e tenta obter a aba Renda Variável
xls_por_aba = carregar_excel_por_url(dados["url"])
nome_aba = "Renda Variável"
df = xls_por_aba[nome_aba]
df = formatar_datas_compra_venda(df)

st.subheader("Tabela de Renda Variável")
st.dataframe(df)

# Seletor de colunas para gráficos (nesta página, gráficos implementados localmente)
colunas = list(df.columns)
if len(colunas) < 2:
    st.warning("Dados insuficientes para gerar gráficos. Selecione outra base ou ajuste as colunas.")
    st.stop()

st.subheader("Gráficos")

carteira_df = df.groupby("Data").agg(Total_Investido=("Total Investido", "sum")).reset_index()    
st.plotly_chart(grafico_linha(carteira_df, "Data", "Total_Investido"))

carteira_df = df.groupby("Descrição").agg(Total_Investido=("Total Investido", "sum")).reset_index()
st.plotly_chart(grafico_pizza(carteira_df, "Descrição", "Total_Investido"), use_container_width=True)


