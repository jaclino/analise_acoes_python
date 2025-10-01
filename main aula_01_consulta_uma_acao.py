# 1- importar as bibliotecas
import streamlit as st
import pandas as pd
import yfinance  as yf # pip install yfinance

# 2 - Criar as funções de carregamento de dados
 #Cotações do Itaú - UTUB4 - 2010 a 2024 (Colocar dentro de uma função)


# Sempre usar esta função ao carregar dados decorator
@st.cache_data # Decorator -> Atribuiu uma funcionalidade para a função abaixo, que vai armazenar as funções no chache de memória / IMPORTANTE

def carregar_dados(empresa): # Pode demorar para rodar tem que colocar a função em um cache / senão editar a função sepre
    # EX: dados_acao = yf.Ticker("ITUB4.SA") # Tem que por .SA para buscar na bolsa do Brasil senão vai pegar do EUA
    # dados_acao = yf.Ticker(empresa) Aula 1 - Pegar uma Ação
    dados_acao = yf.Tickers(empresa) # Aula 2 use tickers para pegar mais de uma ação
    cotacoes_acao = dados_acao.history(start="2020-01-01", end="2024-07-01") # Pegar o histórico da cotação
    #  Não precisar por o period do crusoOs valores válidos são "1d", "5d", "1mo", "3mo", "6mo", "1y", "2y", "5y", "10y", "ytd", "max".
    # cotacoes_acao["Close"] # Vamos pegar a cotação de fechamento mais se pegar assim virá como uma coluna somente sem o periodo /series 
    cotacoes_acao = cotacoes_acao[["Close"]] # colocar dois colchetes ele vai pegar de uma lista de colunas / indice junto
    return cotacoes_acao # para ver as cotações

acoes = ["ITUB4.SA", "PETR4.SA", "MGLU3.SA", "VALE3.SA", "ABEV3.SA", "GGBR4.SA"] # Aula 02 pegar novas ações (site infoMoney) dá para pegar automático

# dados = carregar_dados("ITUB4.SA") # Vai buscar a empresa conforme indicado no exemplo e armazenar os dados em dados Aula 1 
dados = carregar_dados(acoes) # Aula 2 - Para pegar da variável de  mais de uma ação

# print(dados)

# 3 - Preparar as visualizações

# 4 Criar a Interface do streamlit
  # Pode formatar em markdown (A medida que coloco hasthtag no texto ele vai diminuindo)
st.write("""
# App Preço de Ações 
O gráfico abaixo representa a evolução do preço das ações do Itaú (ITUB4) ao longo dos anos
         
""" 
) 

# Criar Gráfico -> Os gráficos tem _chart no final do nome
st.line_chart(dados) # Gráfico de linha = Ele vai automaticamente ver qual a melhor forma de exibir os dados o índice é o x (data) e valores y 

# st.write(dados)  # Mostrar os dados na tela