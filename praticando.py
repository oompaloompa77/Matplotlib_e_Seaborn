import matplotlib.pyplot as plt
import numpy as np

# #1
# meses = ['Jan', 'Fev' , 'Mar' , 'Abr' , 'Mai' , 'Jun' , 'Jul' , 'Ago' , 'Set' , 'Out' , 'Nov' , 'Dez']

# Cambridge = [28, 27, 26, 24, 21, 19, 18, 19, 21, 23, 25, 27]

# Boston = [32, 31, 29, 26, 23, 21, 20, 21, 23, 26, 28, 30]

# plt.plot(meses, Cambridge, color='orange', marker='o', label='Cambridge')
# plt.plot(meses, Boston, color='purple', marker='s', label='Boston')

# plt.title('Temperatura Média Mensal - 2025')
# plt.xlabel('Meses')
# plt.ylabel('Temperatura (°C)')
# plt.legend()      
# plt.grid(True)



# #2
# linguagens = ['Python', 'JavaScript', 'Java', 'C#', 'PHP', 'C++']

# popularidade = [42, 35, 28, 21, 14, 7]

# linguagens = linguagens[::-1]
# popularidade = popularidade[::-1]

# plt.barh(linguagens, popularidade)

# for i, valor in enumerate(popularidade):
#     plt.text(valor + 0.5, i, f'{valor}%', va='center')

# plt.title('Popularidade das Linguagens de Programação - 2025')
# plt.xlabel('Popularidade (%)')



# #3
# np.random.seed(123)
# notas = np.random.normal(7.0, 1.5, 200)  
# notas = np.clip(notas, 0, 10)  

# media = np.mean(notas)

# plt.figure(figsize=(8, 5))
# plt.hist(notas, bins=15, color='skyblue', edgecolor='black', alpha=0.7)

# plt.axvline(media, color='red', linestyle='--', linewidth=2, label=f'Média = {media:.2f}')

# plt.title("Distribuição das Notas da Turma", fontsize=14, fontweight="bold")
# plt.xlabel("Notas")
# plt.ylabel("Número de Alunos")

# plt.legend()

# plt.tight_layout()



# #4
# esportes = ['Futebol', 'Vôlei', 'Basquete', 'Natação', 'Tênis', 'Outros']
# preferencia = [35, 20, 15, 12, 10, 8]  

# cores = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FDCB6E', '#BDC3C7']

# explode = [0.1 if p == max(preferencia) else 0 for p in preferencia]

# plt.figure(figsize=(7, 7))
# plt.pie(preferencia,
#         labels=esportes,
#         colors=cores,
#         explode=explode,
#         autopct='%1.1f%%',  
#         startangle=90,      
#         shadow=True,        
#         textprops={'fontsize': 11})

# plt.title("Preferência por Esportes", fontsize=14, fontweight="bold")
# plt.axis('equal')



# #5
# x = np.linspace(0, 10, 100)
# y1 = np.sin(x)
# y2 = np.cos(x)

# categorias = ['A', 'B', 'C', 'D']
# valores1 = [23, 45, 56, 78]
# valores2 = [45, 34, 30, 50]

# dados_hist = np.random.normal(0, 1, 1000)

# fig, axs = plt.subplots(2, 2, figsize=(12, 8))

# axs[0, 0].plot(x, y1, color='blue', label='sen(x)')
# axs[0, 0].plot(x, y2, color='orange', label='cos(x)')
# axs[0, 0].set_title("Funções Seno e Cosseno")
# axs[0, 0].set_xlabel("x")
# axs[0, 0].set_ylabel("Valor")
# axs[0, 0].legend()
# axs[0, 0].grid(True, linestyle='--', alpha=0.5)

# largura = 0.35
# x_pos = np.arange(len(categorias))
# axs[0, 1].bar(x_pos - largura/2, valores1, largura, color='teal', label='Valores 1')
# axs[0, 1].bar(x_pos + largura/2, valores2, largura, color='salmon', label='Valores 2')
# axs[0, 1].set_title("Comparação de Valores por Categoria")
# axs[0, 1].set_xlabel("Categorias")
# axs[0, 1].set_ylabel("Valores")
# axs[0, 1].set_xticks(x_pos)
# axs[0, 1].set_xticklabels(categorias)
# axs[0, 1].legend()

# axs[1, 0].hist(dados_hist, bins=20, color='purple', edgecolor='black', alpha=0.7)
# axs[1, 0].set_title("Distribuição de Dados Aleatórios")
# axs[1, 0].set_xlabel("Valor")
# axs[1, 0].set_ylabel("Frequência")

# axs[1, 1].scatter(x, y1, color='green', alpha=0.7, edgecolor='black')
# axs[1, 1].set_title("Dispersão: x vs sen(x)")
# axs[1, 1].set_xlabel("x")
# axs[1, 1].set_ylabel("sen(x)")

# plt.suptitle("Dashboard de Métricas", fontsize=16, fontweight="bold")
# plt.tight_layout(rect=[0, 0, 1, 0.96]) 



plt.show()