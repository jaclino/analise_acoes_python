# 1- importar as bibliotecas
import streamlit as st
import pandas as pd
import yfinance as yf  # pip install yfinance


# 2 - Criar a função de carregamento de dados
@st.cache_data
def carregar_dados(empresas):
    dados = pd.DataFrame()
    for empresa in empresas:
        ticker = yf.Ticker(empresa)
        historico = ticker.history(start="2020-01-01", end="2024-07-01")["Close"]
        dados[empresa] = historico
    return dados

# Lista de ações
acoes = ["ITUB4.SA", "PETR4.SA", "MGLU3.SA", "VALE3.SA", "ABEV3.SA", "GGBR4.SA"]
# Carregar dados
dados = carregar_dados(acoes)

# 3 - Interface do streamlit
st.write("""
# App Preço de Ações 
O gráfico abaixo representa a evolução do preço das ações selecionadas ao longo dos anos
""")

# prepara as visualizações e filtros
lista_acoes = st.multiselect("Escolha as ações para visualizar", dados.columns) # A coluna das minhas ações são minhas ações
if lista_acoes: # Para trazer a tabela já filtrada com minha lista
    dados = dados[lista_acoes]
    if len(lista_acoes) == 1:
        acao_unica = lista_acoes[0]
        dados = dados.rename(columns={acao_unica: "Close"})
      
  

# Gráfico
st.line_chart(dados)
