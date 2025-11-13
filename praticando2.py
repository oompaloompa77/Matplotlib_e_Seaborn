import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# #1
# dados = {
#     "Região": ["Sul", "Sudeste", "Centro-Oeste", "Nordeste", "Norte"],
#     "Vendas": [35000, 52000, 27000, 31000, 18000]
# }

# df = pd.DataFrame(dados)
# sns.barplot(data=df, x="Região", y="Vendas", palette="viridis")
# plt.title("Vendas por Região do País")



# #2
# dados = {
#     "Cliente": ["Ana", "Bruno", "Carla", "Daniel", "Eduarda", "Felipe", "Gabriela", "Heitor"],
#     "Satisfação": [8.5, 6.0, 9.0, 7.5, 8.0, 5.5, 9.5, 7.0],
#     "Categoria": ["Premium", "Básico", "Premium", "Básico", "Premium", "Básico", "Premium", "Básico"]
# }
# df = pd.DataFrame(dados)
# sns.boxplot(data=df, x="Categoria", y="Satisfação", palette="Set2")
# plt.title("Satisfação dos Clientes por Categoria")



# #3
# dados = {
#     "Funcionário": ["Alice", "Bruno", "Carlos", "Diana", "Eduardo", "Fernanda", "Gustavo", "Helena"],
#     "Produtividade": [82, 74, 90, 65, 77, 88, 93, 70],
#     "Horas_Semanais": [40, 36, 42, 30, 38, 44, 45, 35]
# }

# df = pd.DataFrame(dados)
# sns.scatterplot(data=df, x="Horas_Semanais", y="Produtividade", color="purple")
# plt.title("Relação entre Produtividade e Horas Semanais")
# plt.xlabel("Horas Semanais")
# plt.ylabel("Produtividade (%)")



# #4
# dados = {
#     "Mês": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"],
#     "Lucro": [12000, 15000, 17000, 14000, 16000, 18000, 22000, 21000, 19000, 23000, 25000, 24000]
# }

# df = pd.DataFrame(dados)
# sns.lineplot(data=df, x="Mês", y="Lucro", marker="o", color="green")
# plt.title("Lucro Mensal da Empresa")



# #5
# dados = {
#     "Aplicativo": ["Instagram", "TikTok", "WhatsApp", "YouTube", "X (Twitter)"],
#     "Minutos por dia": [95, 110, 80, 120, 60]
# }

# df = pd.DataFrame(dados)
# sns.barplot(data=df, x="Aplicativo", y="Minutos por dia", palette="coolwarm")
# plt.title("Tempo Médio Diário em Aplicativos")



# #6
# dados = {
#     "Setor": ["Financeiro", "Comercial", "TI", "RH", "Marketing", "Comercial", "TI", "Financeiro", "Marketing", "RH"],
#     "Idade": [34, 29, 25, 41, 28, 33, 26, 38, 31, 45]
# }

# df = pd.DataFrame(dados)

# sns.set_style("whitegrid")

# sns.boxplot(data=df, x="Setor", y="Idade", palette="pastel")

# plt.title("Distribuição de Idades por Setor", fontsize=14, fontweight="bold")
# plt.xlabel("Setor")
# plt.ylabel("Idade dos Funcionários")

# plt.xticks(rotation=45)

# plt.tight_layout()



# #7
# dados = {
#     "Produto": ["Notebook", "Celular", "Tablet", "Fone", "Monitor"],
#     "Custo": [2500, 1800, 1200, 200, 900],
#     "Receita": [3200, 2300, 1700, 350, 1200]
# }

# df = pd.DataFrame(dados)

# fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# sns.barplot(data=df, x="Produto", y="Custo", ax=axes[0], palette="Reds")
# axes[0].set_title("Custos por Produto")

# sns.barplot(data=df, x="Produto", y="Receita", ax=axes[1], palette="Greens")
# axes[1].set_title("Receita por Produto")

# plt.suptitle("Análise de Custos e Receita")
# plt.tight_layout()

plt.show()
