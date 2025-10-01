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

@st.cache_data # Colocar o cache data para ficar mais rapida
def carregar_tickers_acoes():
    base_tickers = pd.read_csv('IBOV.csv', sep=";", encoding="cp1252") # O arquivo é separado por ponto e virgula e no pandas virgula é o padrão
    tickers = list(base_tickers["Código"]) # Transformar dados da coluna Código em linha 
    tickers = [item + ".SA" for item in tickers] # Incluir o espaço .SA
    return tickers

# Lista de ações para pegar
acoes = carregar_tickers_acoes()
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

# Calculo de performance
texto_performance_ativos = ""

if len(lista_acoes)==0: # Trazer a performance de todas as ações se não tiver sido selecionada
    lista_acoes = list(dados.columns)
elif len(lista_acoes)==1: # Trazer a performance de todas as ações se não tiver sido selecionada
    dados = dados.rename(columns={"Close": acao_unica}) #Trazer a formula de cima para a regra acao única não vai tentar calcular e dar erro, vai mostrar a acao.

carteira = [1000 for acao in lista_acoes] # Colocar 1000 para cada ação da minha lista 1000
total_inicial_carteira = sum(carteira)

for i, acao in enumerate(lista_acoes): # O enumerate vai pegar o indice da lista das acoes 
    performance_ativo = dados[acao].iloc[-1] / dados[acao].iloc[0] -1 # O iloc busca um valor em uma lista do python vai pegar o último menos o  primeiro
    performance_ativo = float(performance_ativo) # Fez o calculo com celulas do pandas então é numpy float tem que convereter em float py
    # :cor[texto] para colocar cor no texto do markdown
    carteira[i] = carteira[i] * (1 + performance_ativo) # Vai multiplicar as acoes pelo percentual da performance e atualizar a carteria
    if performance_ativo > 0:
        texto_performance_ativos = texto_performance_ativos + f"  \n{acao}: :green[{performance_ativo:.1%}]"  # Trazer o texto da ação com uma casa decimal em percentual
    elif performance_ativo < 0:
        texto_performance_ativos = texto_performance_ativos + f"  \n{acao}: :red[{performance_ativo:.1%}]"  # Trazer o texto da ação com uma casa decimal em percentual
    else:
        texto_performance_ativos = texto_performance_ativos + f"  \n{acao}: {performance_ativo:.1%}"  # Trazer o texto da ação com uma casa decimal em percentual

total_final_carteira = sum(carteira)  
performance_carteira = total_final_carteira / total_inicial_carteira - 1

if performance_carteira > 0:
    texto_performance_carteira =f"Performance da carteira com todos os ativos: :green[{performance_carteira:.1%}]"  # Trazer o texto da ação com uma casa decimal em percentual
elif performance_carteira < 0:
    texto_performance_carteira =f"Performance da carteira com todos os ativos: :red[{performance_carteira:.1%}]"  # Trazer o texto da ação com uma casa decimal em percentual
else:
    texto_performance_carteira =f"Performance da carteira com todos os ativos: {performance_carteira:.1%}"  # Trazer o texto da ação com uma casa decimal em percentual


st.write(f"""
### Perfomance dos Ativos 
Essa foi a performance de cada ativo no período selecionado:
{texto_performance_ativos} 

{texto_performance_carteira}                
""")
# :cor[texto] para colocar cor no texto do markdown