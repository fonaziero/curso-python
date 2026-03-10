# Modulo Bibliotecas - Licao 5: pandas basico
# Objetivo: ler dados tabulares e fazer filtros simples.

import pandas as pd

dados = {
    "nome": ["Ana", "Bruno", "Carla"],
    "nota": [8.5, 5.0, 9.0]
}

df = pd.DataFrame(dados)
print("DataFrame completo:")
print(df)

aprovados = df[df["nota"] >= 6]
print("\nAprovados:")
print(aprovados)

print("\nMedia das notas:", df["nota"].mean())

# CONCEITOS PRATICADOS: pandas DataFrame, filtro, media, exportacao
# EXERCICIOS
# 1) Adicione coluna "turma" no DataFrame.
# 2) Mostre alunos com nota < 6.
# 3) Salve o DataFrame em "alunos.csv".
