import streamlit as st
import os

# Configuração da página
st.set_page_config(
    page_title="Dashboard de Investimentos",
    page_icon="💰",
    initial_sidebar_state="expanded"
)

paginas = {
    "": [
        st.Page("paginas/home.py", title="Página Inicial", icon="💰", default=True)
    ],
    "Abas Disponíveis": [
        st.Page("paginas/renda_fixa.py", title="Renda Fixa", icon="💼"),
        st.Page("paginas/renda_variavel.py", title="Renda Variável", icon="📈"),
        st.Page("paginas/proventos.py", title="Proventos", icon="💵"),
        st.Page("paginas/cripto.py", title="Cripto", icon="🪙"),
        st.Page("paginas/visao_geral.py", title="Visão Geral do Portfólio", icon="📊"),
    ],
}

pg = st.navigation(paginas)
pg.run() 