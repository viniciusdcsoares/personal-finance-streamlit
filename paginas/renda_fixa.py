import streamlit as st
from funcoes import (
    obter_investimentos_configurados,
    autenticar_usuario_por_senha,
    carregar_excel_por_url,
    formatar_datas_compra_venda,
    grafico_linha,
    grafico_pizza,
    grafico_barras,
)


st.title("Renda Fixa")

# Usa autenticação armazenada na Home
auth = st.session_state.get("auth")
if not auth:
    st.info("Acesse a Página Inicial e informe a senha para continuar.")
    st.stop()

pessoa = auth["pessoa"]
dados = auth["dados"]
st.success(f"Bem-vindo(a), {pessoa}!")

# Carrega planilha e tenta obter a aba Renda Fixa
xls_por_aba = carregar_excel_por_url(dados["url"])
nome_aba = "Renda Fixa"
if nome_aba not in xls_por_aba:
    st.error(f"A aba '{nome_aba}' não foi encontrada na planilha.")
    st.stop()

df = xls_por_aba[nome_aba]
df = formatar_datas_compra_venda(df)

st.subheader("Tabela de Renda Fixa")
st.dataframe(df)

# Seletor de colunas para gráficos
colunas = list(df.columns)
if len(colunas) < 2:
    st.warning("Dados insuficientes para gerar gráficos. Selecione outra base ou ajuste as colunas.")
    st.stop()

st.subheader("Gráficos")


carteira_df = df.groupby("Data").agg(Total_Investido=("Total Investido", "sum")).reset_index()    
st.plotly_chart(grafico_linha(carteira_df, "Data", "Total_Investido"))

carteira_df_2 = df.groupby("Descrição").agg(Total_Investido=("Total Investido", "sum")).reset_index()
st.plotly_chart(grafico_pizza(carteira_df_2, "Descrição", "Total_Investido"), use_container_width=True)

carteira_df_3 = df.groupby("Categoria").agg(Total_Investido=("Total Investido", "sum")).reset_index()
st.plotly_chart(grafico_pizza(carteira_df_2, "Categoria", "Total_Investido"), use_container_width=True)
