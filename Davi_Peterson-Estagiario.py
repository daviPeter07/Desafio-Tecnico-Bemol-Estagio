import pandas as pd
import unicodedata

# Função para remover acentos dos textos
def remover_acentos(texto):
    texto = str(texto)
    nfkd_form = unicodedata.normalize('NFKD', texto)
    return "".join([c for c in nfkd_form if not unicodedata.combining(c)])

# Data frame
df = pd.read_excel("base_dados_basico.xlsx")

# Define quais colunas queremos limpar
colunas_texto = ['Unidade', 'Categoria', 'Produto', 'Cod_vendedor']

# Loop para remover acentos e espaços de todas as colunas de texto
for coluna in colunas_texto:
    df[coluna] = df[coluna].apply(remover_acentos)
    df[coluna] = df[coluna].str.strip()

# Transforma para string e tira o espaço em branco, e depois formata para numero denovo com validação de erro
df['Valor Total'] = pd.to_numeric(df['Valor Total'].astype(str).str.strip(), errors='coerce')
df['Valor Unitário'] = pd.to_numeric(df['Valor Unitário'].astype(str).str.strip(), errors='coerce')
df['Qtd'] = pd.to_numeric(df['Qtd'].astype(str).str.strip(), errors='coerce')

# Remove todo arquivo NaN
df_limpo = df.dropna()

# Resumo do data frame
df_limpo.info()

# ============================
# QUESTÃO 1
# ============================

# Itera as colunas de Unidade e Soma de valor total de cada unidade
soma_por_unidade = df_limpo.groupby('Unidade')['Valor Total'].sum()
resposta_q1 = soma_por_unidade
# Formatação do valor para R$
soma_formatada = resposta_q1.map('R$ {:,.2f}'.format)
# Formatação de valor transformando em decimal
soma_formatada_br = soma_formatada.str.replace(',', 'TEMP').str.replace('.', ',').str.replace('TEMP', '.')

# Log de resposta questão 1
print(soma_formatada_br)

# ============================
# QUESTÃO 2
# ============================

# Pega posição e valor na planilha de Unidade e Valor total
unidade_maior = soma_por_unidade.idxmax()
# Pega o maior numero da coluna Valor Total
valor_maior = soma_por_unidade.max()
# Define a unidade maior
df_unidade_maior = df_limpo[df_limpo['Unidade'] == unidade_maior]
# Itera a coluna de produtos e  Soma da quantidade de Quantidade
produtos_agrupados = df_unidade_maior.groupby('Produto')['Qtd'].sum()
# Pega posição e valor na planilha de Produto e Qtd
produto_mais_vendido = produtos_agrupados.idxmax()
# Pega o maior numero da coluna Valor Total
quantidade_vendida = produtos_agrupados.max()

resposta_unidade_q2 = unidade_maior
resposta_produto_q2 = produto_mais_vendido
resposta_valor_total_q2 = valor_maior
resposta_qtd_produto_q2 = quantidade_vendida

# Log de resposta questão 2
print("\n")
print(f"Unidade com maior venda: {resposta_unidade_q2}")
print(f"Valor total da unidade: R$ {resposta_valor_total_q2:,.2f}")
print(f"Produto mais vendido nessa unidade: {resposta_produto_q2}")
print(f"Quantidade vendida do produto: {resposta_qtd_produto_q2}")

# ============================
# QUESTÃO 3
# ============================

# Iteração de valores da coluna Cod_vendedor, e somamos seu valor total de vendas
vendas_por_vendedor = df_limpo.groupby('Cod_vendedor')['Valor Total'].sum()
# Pega posição e valor na planilha de Cod_vendedor e Valor Total
vendedor_maior = vendas_por_vendedor.idxmax()
# Pega o valor maximo das vendas por vendedor
total_vendido = vendas_por_vendedor.max()

resposta_vendedor_q3 = vendedor_maior
resposta_valor_q3 = total_vendido

# Log de resposta questão 3
print("\n")
print(f"Vendedor com maior venda: {resposta_vendedor_q3}")
print(f"Valor total vendido: R$ {resposta_valor_q3:,.2f}")

# ============================
# QUESTÃO 4
# ============================

# Iteração de valores da coluna de centro e categoria, e somamos seu valor total
faturamento_centro_categoria = df_limpo.groupby(['Centro', 'Categoria'])['Valor Total'].sum()

resposta_q4 = faturamento_centro_categoria

# Log de resposta questão 4
print("\n")
print("Faturamento por Categoria em cada Centro de Vendas:")
# Formatação para Reais
soma_formatada_q4 = resposta_q4.map('R$ {:,.2f}'.format)
# Formatação para número decimal
soma_formatada_br_q4 = soma_formatada_q4.str.replace(',', 'TEMP').str.replace('.', ',').str.replace('TEMP', '.')
print(soma_formatada_br_q4)

# ============================
# QUESTÃO 5
# ============================

# Iteração dos valores de Centro e valor total, somando os valores totais de cada centro e dividindo pelo numero de vendas do centro
ticket_medio_por_centro = df_limpo.groupby('Centro')['Valor Total'].mean()

# Pega posição e valor na planilha de Centro e Valor Total
centro_maior_ticket = ticket_medio_por_centro.idxmax()
# Pega o valor maximo
ticket_medio_maior = ticket_medio_por_centro.max()

resposta_centro_q5 = centro_maior_ticket
resposta_ticket_q5 = ticket_medio_maior

# Log de resposta questão 5
print("\n")
print(f"Centro com maior ticket medio: {resposta_centro_q5}")
print(f"Ticket medio do centro: R$ {resposta_ticket_q5:,.2f}")

# ============================
# QUESTÃO 6
# ============================

# Pegamos a unidade com o maior numero de vendas
unidade_mais_transacoes = df_limpo['Unidade'].value_counts().idxmax()
# Filtra dados apenas da nossa unidade
df_unidade_filtrada = df_limpo[df_limpo['Unidade'] == unidade_mais_transacoes]
# Pegamos a categoria mais vendida da nossa unidade
categoria_mais_vendida = df_unidade_filtrada.groupby('Categoria')['Qtd'].sum().idxmax()
# Filtra os numeoos da categoria mais vendida
df_categoria_filtrada = df_unidade_filtrada[df_unidade_filtrada['Categoria'] == categoria_mais_vendida]
# Na categoria filtrada, encontra o produto mais vendido e sua quantidade total
vendas_produto_final = df_categoria_filtrada.groupby('Produto')['Qtd'].sum()
produto_final_campeao = vendas_produto_final.idxmax()
qtd_produto_final = vendas_produto_final.max()

resposta_unidade_q6 = unidade_mais_transacoes
resposta_categoria_q6 = categoria_mais_vendida
resposta_produto_q6 = produto_final_campeao
resposta_qtd_q6 = qtd_produto_final

# Log de resposta queestão 6
print("\n")
print(f"Unidade com maior numero de vendas: {resposta_unidade_q6}")
print(f"Categoria mais vendida nessa unidade: {resposta_categoria_q6}")
print(f"Produto mais vendido dentro desta categoria: {resposta_produto_q6}")
print(f"Quantidade de unidades vendidas do produto: {resposta_qtd_q6}")

# ============================
# QUESTÃO 7
# ============================

# Pegamos o valor total de cada produto em cada centro
vendas_produto_centro = df_limpo.groupby(['Centro', 'Produto'])['Valor Total'].sum()
# Para cada centro, pega os 2 produtos com maior faturamento
top_2_por_centro = vendas_produto_centro.groupby(level='Centro').nlargest(2)
# Itera em cada centro pegando a diferença percentual
centros = top_2_por_centro.index.get_level_values(0).unique()
diferencas = {}

for centro in centros:
    top_produtos_do_centro = top_2_por_centro.loc[centro]
    
    # Obrigatorio o centro tem pelo menos 2 produtos para comparar
    if len(top_produtos_do_centro) == 2:
        venda_campeao = top_produtos_do_centro.iloc[0]
        venda_vice = top_produtos_do_centro.iloc[1]
        
        diferenca_percentual = ((venda_campeao - venda_vice) / venda_vice) * 100
        diferencas[centro] = diferenca_percentual

# Encontra o centro com a maior diferença percentual
centro_maior_dif = None
maior_dif_percentual = 0

# Garante que o dicionário não está vazio
if diferencas: 
    diferencas_series = pd.Series(diferencas)
    centro_maior_dif = diferencas_series.idxmax()
    maior_dif_percentual = diferencas_series.max()

resposta_centro_q7 = centro_maior_dif
resposta_dif_q7 = maior_dif_percentual

if resposta_centro_q7:
    # Pega os nomes dos produtos top 1 e top 2
    produto_1_q7 = top_2_por_centro.loc[resposta_centro_q7].index[0][1]
    produto_2_q7 = top_2_por_centro.loc[resposta_centro_q7].index[1][0]

    # Logs de resposta questão 7 pronto com validação de erro
    print("\n")
    print(f"Centro com a maior diferenca entre 1 e 2 lugar: {resposta_centro_q7}")
    print(f"Produto top 1 no centro: '{produto_1_q7}'")
    print(f"Produto top 2 no centro: '{produto_2_q7}'")
    print(f"Diferenca percentual entre eles: {resposta_dif_q7:.2f}%")
else:
    print("Nao foi possível calcular (nenhum centro tinha pelo menos 2 produtos com vendas).")

# ============================
# QUESTÃO 8
# ============================

# Calcula o faturamento total de cada categoria
vendas_por_categoria = df_limpo.groupby('Categoria')['Valor Total'].sum()

# Calcula o faturamento total geral
total_geral_vendas = df_limpo['Valor Total'].sum()

# Calcula o percentual de cada categoria em relação ao total
percentual_por_categoria = (vendas_por_categoria / total_geral_vendas) * 100

resposta_q8 = percentual_por_categoria

# Log de resposta questão 8
print("\n")
print("Percentual de Vendas por Categoria:")
print(resposta_q8.map('{:.2f}%'.format))

# ============================
# QUESTÃO 9
# ============================

# Calcula o faturamento total de cada vendedor
vendas_por_vendedor = df_limpo.groupby('Cod_vendedor')['Valor Total'].sum()

# Usa .nsmallest(5) para pegar os 5 vendedores com os menores valores
cinco_menores_vendedores = vendas_por_vendedor.nsmallest(5)

resposta_q9 = cinco_menores_vendedores

# Log de resposta questão 9
print("\n")
print("Os 5 vendedores com menor desempenho em vendas:")
soma_formatada_q9 = resposta_q9.map('R$ {:,.2f}'.format)
soma_formatada_br_q9 = soma_formatada_q9.str.replace(',', 'TEMP').str.replace('.', ',').str.replace('TEMP', '.')
print(soma_formatada_br_q9)

# ============================
# QUESTÃO 9
# ============================

# Agrupa por unidade e calcula a media da coluna de quantidade
media_produtos_por_unidade = df_limpo.groupby('Unidade')['Qtd'].mean()

resposta_q10 = media_produtos_por_unidade

# Log da questão 10
print("\n")
print("Media de produtos vendidos por transacao em cada Unidade:")
# Arredonda para 2 casas decimais para ficar mais legível
print(resposta_q10.round(2))

'''
1) 
Amazonas Shopping    R$ 43.910.780,03
Avenida              R$ 43.800.660,75
Camapua              R$ 40.989.667,08
Cidade Nova          R$ 45.205.830,50
Eduardo Gomes        R$ 40.025.465,97
Nova Cidade          R$ 37.241.424,97

2) 
Unidade com maior venda: Cidade Nova
Valor total da unidade: R$ 45,205,830.50
Produto mais vendido nessa unidade: fogao
Quantidade vendida do produto: 1234

3)
Vendedor com maior venda: 19876 - Carla
Valor total vendido: R$ 51,947,846.96

4)
Faturamento por Categoria em cada Centro de Vendas:
Centro  Categoria       
101     Eletrodomesticos    R$ 11.168.244,60
        Eletroportateis      R$ 9.944.367,87
        Informatica          R$ 9.863.160,13
        Moveis              R$ 10.594.977,27
102     Eletrodomesticos     R$ 9.424.762,74
        Eletroportateis     R$ 10.392.049,98
        Informatica         R$ 10.082.301,88
        Moveis              R$ 10.671.704,58
103     Eletrodomesticos     R$ 9.797.512,90
        Eletroportateis     R$ 11.253.812,67
        Informatica         R$ 11.058.309,23
        Moveis               R$ 9.507.664,41
104     Eletrodomesticos    R$ 11.749.653,99
        Eletroportateis     R$ 11.204.620,96
        Informatica         R$ 10.319.860,66
        Moveis              R$ 10.130.419,27
105     Eletrodomesticos    R$ 11.285.022,81
        Eletroportateis     R$ 11.074.501,61
        Informatica         R$ 10.604.087,04
        Moveis               R$ 9.519.718,71
106     Eletrodomesticos    R$ 10.213.648,34
        Eletroportateis     R$ 10.326.388,27
        Informatica          R$ 9.763.645,11
        Moveis              R$ 11.223.394,27

5)
Centro com maior ticket medio: 104
Ticket medio do centro: R$ 27,195.84

6)
Unidade com maior numero de vendas: Avenida
Categoria mais vendida nessa unidade: Eletroportateis
Produto mais vendido dentro desta categoria: ferro de passar
Quantidade de unidades vendidas do produto: 1125

7)
Centro com a maior diferenca entre 1 e 2 lugar: 104
Produto top 1 no centro: 'fogao'
Produto top 2 no centro: '104'
Diferenca percentual entre eles: 22.91%

8)
Percentual de Vendas por Categoria:
Categoria
Eletrodomesticos    25.34%
Eletroportateis     25.56%
Informatica         24.56%
Moveis              24.54%

9)
Os 5 vendedores com menor desempenho em vendas:
Cod_vendedor
29854 - Fernando    R$ 48.372.286,42
28765 - Patricia    R$ 49.384.144,86
23567 - Joao        R$ 49.742.174,01
17988 - Luciana     R$ 51.727.377,05
19876 - Carla       R$ 51.947.846,96

10)
Media de produtos vendidos por transacao em cada Unidade:
Unidade
Amazonas Shopping    10.60
Avenida              10.67
Camapua              10.39
Cidade Nova          10.87
Eduardo Gomes        10.56
Nova Cidade          10.40
'''