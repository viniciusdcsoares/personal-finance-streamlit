import streamlit as st
from funcoes import (
    obter_investimentos_configurados,
    autenticar_usuario_por_senha,
    carregar_excel_por_url,
    listar_abas,
    obter_aba,
    formatar_datas_compra_venda,
)


st.title("💰 Dashboard de Investimentos")

investidores_cfg = obter_investimentos_configurados()

# Campo de senha apenas na Home; autenticação é salva na sessão
senha = st.text_input("Digite sua senha:", type="password", key="senha_home")

if senha and "auth" not in st.session_state:
    autenticado = autenticar_usuario_por_senha(investidores_cfg, senha)
    if autenticado:
        pessoa, dados = autenticado
        st.session_state["auth"] = {"pessoa": pessoa, "dados": dados}
    else:
        st.error("Senha incorreta! Tente novamente.")

auth = st.session_state.get("auth")

if not auth:
    st.info("Informe a senha para visualizar seus dados.")
    st.stop()

pessoa = auth["pessoa"]
dados = auth["dados"]
st.success(f"Bem-vindo(a), {pessoa}!")

# Botão de sair (limpa sessão)
col_logout, _ = st.columns([1, 9])
with col_logout:
    if st.button("Sair"):
        st.session_state.pop("auth", None)
        st.experimental_rerun()

# Carrega planilha e exibe uma aba escolhida
xls_por_aba = carregar_excel_por_url(dados["url"])
abas = listar_abas(xls_por_aba)
aba_escolhida = st.selectbox("Escolha uma aba", abas)
df_aba = obter_aba(xls_por_aba, aba_escolhida)
df_aba = formatar_datas_compra_venda(df_aba)
st.dataframe(df_aba)