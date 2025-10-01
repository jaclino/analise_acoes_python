# 1- importar as bibliotecas
import streamlit as st
import pandas as pd
import yfinance as yf  # pip install yfinance
from datetime import timedelta

# 2 - Função puxa os dados do yahoo finance
@st.cache_data
def carregar_dados(empresas):
    dados = pd.DataFrame()
    for empresa in empresas:
        ticker = yf.Ticker(empresa)
        historico = ticker.history(start="2020-01-01", end="2024-07-01")["Close"]
        dados[empresa] = historico
    return dados

# Lista de ações para pegar
acoes = ["ITUB4.SA", "PETR4.SA", "MGLU3.SA", "VALE3.SA", "ABEV3.SA", "GGBR4.SA"]
# Carregar dados
dados = carregar_dados(acoes)

# 3 - Interface do streamlit
st.write("""
# App Preço de Ações 
O gráfico abaixo representa a evolução do preço das ações selecionadas ao longo dos anos
""")

# Preparar a visualição de filtros
# Criar o sidebar
st.sidebar.header("Filtros") 


# filtro de ações
lista_acoes = st.sidebar.multiselect("Escolha as ações para visualizar", dados.columns) # A coluna das minhas ações são minhas ações
if lista_acoes: # Para trazer a tabela já filtrada com minha lista
    dados = dados[lista_acoes]
    if len(lista_acoes) == 1:
        acao_unica = lista_acoes[0]
        dados = dados.rename(columns={acao_unica: "Close"})
      
 # filtro de datas
data_inicial = dados.index.min().to_pydatetime() # Coluna 1 é o índice e tem que converter para data esta no formato timestamp
data_final = dados.index.max().to_pydatetime() # Coluna 1 é o índice e tem que converter para data 
intervalo_data = st.sidebar.slider("Selecione o período",
                                   min_value=data_inicial, 
                                   max_value=data_final, 
                                   value=(data_inicial, data_final),
                                   step=timedelta(days=30)) # Poderia colocar uma data inicial e final # Criou-se uma tupla para criar um intervalo
                                                                      
print(intervalo_data)
dados = dados.loc[intervalo_data[0]:intervalo_data[1]] # Código para que pegue a seleção do usuário, ou seja para que filtre a tabela

# Gráfico
st.line_chart(dados)
