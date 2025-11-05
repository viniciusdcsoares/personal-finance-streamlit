import pandas as pd
import streamlit as st
import plotly.express as px
import os
import json

# ============================
# Funções utilitárias de dados
# ============================

def carregar_excel_por_url(url: str) -> dict:
    """
    Lê um arquivo Excel remoto (Google Sheets exportado como xlsx) e
    retorna um dicionário onde as chaves são os nomes das abas e os
    valores são DataFrames do pandas.

    Parâmetros:
        url (str): URL de exportação para xlsx.

    Retorna:
        dict[str, pd.DataFrame]: Mapeamento nome_da_aba -> DataFrame.
    """
    # O pandas faz o download e a leitura direto da URL.
    return pd.read_excel(url, sheet_name=None)


def listar_abas(xls_por_aba: dict) -> list:
    """
    Lista os nomes das abas disponíveis no dicionário retornado pelo pandas.
    """
    return list(xls_por_aba.keys())


def obter_aba(xls_por_aba: dict, nome_aba: str) -> pd.DataFrame:
    """
    Retorna o DataFrame correspondente ao nome da aba informado.
    Lança KeyError se a aba não existir.
    """
    return xls_por_aba[nome_aba]


# ============================
# Autenticação e seleção user
# ============================

def autenticar_usuario_por_senha(investidores: dict, senha_digitada: str):
    """
    Compara a senha digitada com o dicionário de investidores e retorna
    uma tupla (nome_pessoa, dados) se houver correspondência. Caso não
    haja, retorna None.
    """
    for pessoa, dados in investidores.items():
        if dados.get("senha") == senha_digitada:
            return pessoa, dados
    return None


def obter_investimentos_configurados() -> dict:
    """
    Obtém o dicionário de autenticação de st.secrets["auths"].
    """

    return dict(st.secrets["auths"])



# ============================
# Formatação de dados
# ============================

def formatar_datas_compra_venda(df: pd.DataFrame) -> pd.DataFrame:
    """
    Formata as colunas de data de compra e data de venda no padrão
    brasileiro dd/mm/aaaa, quando existirem.

    Regras de detecção de coluna:
      - nome da coluna contém "data"
      - comparação case-insensitive
    """
    if df is None or df.empty:
        return df

    df_formatado = df.copy()
    nomes_colunas = list(df_formatado.columns)

    for nome in nomes_colunas:
        nome_lower = str(nome).lower()
        if ("data" in nome_lower):
            # Tenta converter para datetime e então formatar como dd/mm/aaaa
            serie_dt = pd.to_datetime(df_formatado[nome], errors="coerce", dayfirst=True)
            df_formatado[nome] = serie_dt.dt.strftime("%d/%m/%Y").fillna("")

    return df_formatado

def normalizar_renda_variavel(df: pd.DataFrame) -> pd.DataFrame:
    df["Quantidade"] = df.apply(lambda x: -x["Quantidade"] if x["Tipo"] == "Venda" else x["Quantidade"], axis=1)

    # Consolida por ativo
    carteira = df.groupby("Sigla").agg(
        Quantidade_Final=("Quantidade", "sum"),
        Total_Investido=("Total Investido", "sum")
    ).reset_index()

    # Filtra apenas ativos ainda na carteira
    carteira = carteira[carteira["Quantidade_Final"] > 0]

    # Calcula preço médio
    carteira["Preco_Medio"] = carteira["Total_Investido"] / carteira["Quantidade_Final"]

    carteira




# ============================
# Gráficos (base)
# ============================

def grafico_linha(df: pd.DataFrame, coluna_x: str, coluna_y: str):
    """
    Retorna um gráfico de linha (Plotly) para as colunas informadas.
    """
    if df is None or df.empty or coluna_x not in df.columns or coluna_y not in df.columns:
        return None
    return px.line(df, x=coluna_x, y=coluna_y, markers=True)


def grafico_pizza(df: pd.DataFrame, coluna_nomes: str, coluna_valores: str):
    """
    Retorna um gráfico de pizza (Plotly) para as colunas informadas.
    """
    if df is None or df.empty or coluna_nomes not in df.columns or coluna_valores not in df.columns:
        return None
    return px.pie(df, names=coluna_nomes, values=coluna_valores, hole=0)


def grafico_barras(df: pd.DataFrame, coluna_x: str, coluna_y: str):
    """
    Retorna um gráfico de barras (Plotly) para as colunas informadas.
    """
    if df is None or df.empty or coluna_x not in df.columns or coluna_y not in df.columns:
        return None
    return px.bar(df, x=coluna_x, y=coluna_y)
