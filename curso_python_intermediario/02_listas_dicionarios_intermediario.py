# Modulo Intermediario - Licao 2: Listas e dicionarios
# Objetivo: filtrar dados e calcular informacoes simples.

alunos = [
    {"nome": "Ana", "nota": 8},
    {"nome": "Bruno", "nota": 5},
    {"nome": "Carla", "nota": 9},
    {"nome": "Diego", "nota": 6}
]

aprovados = []
for aluno in alunos:
    if aluno["nota"] >= 6:
        aprovados.append(aluno["nome"])

soma_notas = 0
for aluno in alunos:
    soma_notas = soma_notas + aluno["nota"]

media = soma_notas / len(alunos)

print("Aprovados:", aprovados)
print("Media da turma:", media)

# CONCEITOS PRATICADOS: lista de dicionarios, filtro, agregacao
# EXERCICIOS
# 1) Mostre o nome dos alunos com nota menor que 6.
# 2) Descubra a maior nota da lista.
# 3) Crie uma nova lista so com as notas (ex: [8, 5, 9, 6]).
