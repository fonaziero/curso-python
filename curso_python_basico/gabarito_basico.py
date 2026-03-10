# Gabarito basico - solucoes simples dos exercicios
# Dica: compare com sua resposta e teste no terminal.

# =========================
# Licao 1 - 01_ola_mundo.py
# =========================
print("Oi! Este e meu texto novo.")
print("Hoje eu aprendi print no Python.")
print("Meu nome e Joao.")
print("Eu moro em Recife.")

# =========================
# Licao 2 - 02_variaveis.py
# =========================
nome = "Joao"
idade = 30
altura = 1.75
estudando_python = True
comida_favorita = "pizza"

print("Nome:", nome)
print("Idade:", idade)
print("Altura:", altura)
print("Estudando Python?", estudando_python)
print("Comida favorita:", comida_favorita)

# =========================
# Licao 3 - 03_entrada_saida.py
# =========================
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
cidade = input("Digite sua cidade: ")
numero1 = int(input("Digite um numero: "))
numero2 = int(input("Digite outro numero: "))

print("Prazer,", nome)
print("Voce mora em", cidade)
print("Ano que vem voce tera", idade + 1, "anos")
print("Dobro do primeiro numero:", numero1 * 2)
print("Soma dos dois numeros:", numero1 + numero2)

# =========================
# Licao 4 - 04_condicoes.py
# =========================
numero = int(input("Digite um numero: "))
if numero >= 0:
    print("Numero positivo")
else:
    print("Numero negativo")

nota = float(input("Digite a nota (0 a 10): "))
if nota >= 6:
    print("Aprovado")
else:
    print("Reprovado")

senha = input("Digite a senha: ")
if senha == "1234":
    print("Senha correta")
else:
    print("Senha incorreta")

# =========================
# Licao 5 - 05_repeticao_for.py
# =========================
for n in range(1, 11):
    print(n)

for n in range(10, 0, -1):
    print(n)

for n in range(1, 11):
    print("5 x", n, "=", 5 * n)

# =========================
# Licao 6 - 06_listas.py
# =========================
cores = ["azul", "verde", "amarelo"]
cores.append("vermelho")

for cor in cores:
    print(cor)

# =========================
# Licao 7 - 07_while.py
# =========================
contador = 1
while contador <= 10:
    print(contador)
    contador = contador + 1

numero = 2
while numero <= 20:
    print(numero)
    numero = numero + 2

senha = ""
while senha != "1234":
    senha = input("Digite a senha: ")
print("Senha correta")

# =========================
# Licao 8 - 08_funcoes.py
# =========================
def frase_aprendizado():
    print("Estou aprendendo Python")


def mostrar_idade(idade):
    print("Voce tem", idade, "anos")


def multiplicar(a, b):
    return a * b

frase_aprendizado()
mostrar_idade(20)
print("Multiplicacao:", multiplicar(3, 4))

# =========================
# Licao 9 - 09_dicionarios.py
# =========================
carro = {
    "marca": "Toyota",
    "modelo": "Corolla",
    "ano": 2020
}

print("Modelo:", carro["modelo"])
carro["cor"] = "Prata"
print("Carro final:", carro)

# =========================
# Licao 10 - 10_arquivos_txt.py
# =========================
with open("lista_compras.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Arroz\n")
    arquivo.write("Feijao\n")
    arquivo.write("Leite\n")

with open("lista_compras.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())

with open("lista_compras.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("Cafe\n")

print("Item adicionado com sucesso.")
