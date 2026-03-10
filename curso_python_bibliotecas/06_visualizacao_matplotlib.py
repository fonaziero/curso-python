# Modulo Bibliotecas - Licao 6: matplotlib
# Objetivo: criar grafico simples.

import matplotlib.pyplot as plt

meses = ["Jan", "Fev", "Mar", "Abr"]
vendas = [100, 140, 120, 160]

plt.plot(meses, vendas, marker="o")
plt.title("Vendas por mes")
plt.xlabel("Mes")
plt.ylabel("Vendas")
plt.grid(True)
plt.show()

# CONCEITOS PRATICADOS: matplotlib, grafico de linha e barra
# EXERCICIOS
# 1) Troque para grafico de barras (plt.bar).
# 2) Mude os valores e o titulo.
# 3) Crie um segundo grafico com outro conjunto de dados.
