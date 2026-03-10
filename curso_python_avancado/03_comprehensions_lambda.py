# Modulo Avancado - Licao 3: Comprehensions e lambda
# Objetivo: escrever transformacoes de dados de forma concisa.

numeros = [1, 2, 3, 4, 5, 6]
quadrados = [n * n for n in numeros]
pares = [n for n in numeros if n % 2 == 0]

print("Quadrados:", quadrados)
print("Pares:", pares)

ordenados_desc = sorted(numeros, key=lambda x: -x)
print("Ordenados desc:", ordenados_desc)

# CONCEITOS PRATICADOS: list/dict comprehension, lambda, sorted
# EXERCICIOS
# 1) Crie uma lista com cubos dos numeros de 1 a 10.
# 2) Crie um dicionario com numero e seu quadrado.
# 3) Ordene uma lista de nomes pelo tamanho usando lambda.
