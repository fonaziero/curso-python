# Licao 3: Entrada e saida
# Objetivo: receber dados do teclado com input().

nome = input("Digite seu nome: ")
idade_texto = input("Digite sua idade: ")

# input sempre retorna texto.
# Se quiser numero, converta com int().
idade = int(idade_texto)

print("Prazer,", nome)
print("Ano que vem voce tera", idade + 1, "anos")

# CONCEITOS PRATICADOS: input, conversao de tipos (int), operacoes matematicas
# EXERCICIOS
# 1) Pergunte a cidade da pessoa e mostre na tela.
# 2) Pergunte um numero e mostre o dobro dele.
# 3) Pergunte outro numero e mostre a soma dos dois.
