# Gabarito Intermediario - solucoes simples (Licoes 01 a 10)
# Dica: cada bloco usa nomes proprios por licao para facilitar estudo isolado.

import json

# =========================
# Licao 01 - Funcoes
# =========================
def media_l1(n1, n2, n3):
    return (n1 + n2 + n3) / 3


def saudacao_l1(nome, idioma="pt"):
    if idioma == "en":
        return "Hello, " + nome
    return "Ola, " + nome


def eh_par_l1(numero):
    return numero % 2 == 0


print("Media:", media_l1(7, 8, 9))
print(saudacao_l1("Ana"))
print(saudacao_l1("Ana", "en"))
print("10 e par?", eh_par_l1(10))

# =========================
# Licao 02 - Listas e dicionarios
# =========================
alunos_l2 = [
    {"nome": "Ana", "nota": 8},
    {"nome": "Bruno", "nota": 5},
    {"nome": "Carla", "nota": 9},
    {"nome": "Diego", "nota": 6},
]

for aluno_l2 in alunos_l2:
    if aluno_l2["nota"] < 6:
        print("Reprovado:", aluno_l2["nome"])

maior_nota_l2 = alunos_l2[0]["nota"]
for aluno_l2 in alunos_l2:
    if aluno_l2["nota"] > maior_nota_l2:
        maior_nota_l2 = aluno_l2["nota"]

notas_l2 = []
for aluno_l2 in alunos_l2:
    notas_l2.append(aluno_l2["nota"])

print("Maior nota:", maior_nota_l2)
print("Notas:", notas_l2)

# =========================
# Licao 03 - Tratamento de erros
# =========================
try:
    n1_l3 = float(input("L3 - Digite o primeiro numero: "))
    n2_l3 = float(input("L3 - Digite o segundo numero: "))
    print("Divisao:", n1_l3 / n2_l3)
except ValueError:
    print("Entrada invalida.")
except ZeroDivisionError:
    print("Nao e permitido dividir por zero.")

while True:
    entrada_l3 = input("L3 - Digite um numero inteiro valido: ")
    try:
        numero_l3 = int(entrada_l3)
        print("Numero valido:", numero_l3)
        break
    except ValueError:
        print("Tente novamente.")

# =========================
# Licao 04 - Arquivos JSON
# =========================
contatos_l4 = [
    {"nome": "Ana", "telefone": "1111-1111"},
    {"nome": "Bruno", "telefone": "2222-2222"},
    {"nome": "Carla", "telefone": "3333-3333"},
]

with open("contatos_l4.json", "w", encoding="utf-8") as arquivo_l4:
    json.dump(contatos_l4, arquivo_l4, ensure_ascii=False, indent=2)

with open("contatos_l4.json", "r", encoding="utf-8") as arquivo_l4:
    dados_l4 = json.load(arquivo_l4)

for contato_l4 in dados_l4:
    print("Nome:", contato_l4["nome"])

produtos_l4 = [
    {"nome": "Teclado", "preco": 100.0},
    {"nome": "Mouse", "preco": 60.0},
]
with open("produtos.json", "w", encoding="utf-8") as arquivo_l4_prod:
    json.dump(produtos_l4, arquivo_l4_prod, ensure_ascii=False, indent=2)

# =========================
# Licao 05 - Classes e objetos
# =========================
class ProdutoL5:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def exibir(self):
        print("Produto:", self.nome, "| Preco:", self.preco)


p1_l5 = ProdutoL5("Caderno", 25.0)
p2_l5 = ProdutoL5("Caneta", 3.5)
p1_l5.exibir()
p2_l5.exibir()

# =========================
# Licao 06 - Exercicios classes e objetos
# =========================
class LivroL6:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def resumo(self):
        print(self.titulo, "-", self.autor, "-", self.paginas, "paginas")


class ContaBancariaL6:
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0

    def depositar(self, valor):
        if valor <= 0:
            print("Valor invalido para deposito")
            return
        self.saldo += valor

    def sacar(self, valor):
        if valor <= 0:
            print("Valor invalido para saque")
            return
        if valor > self.saldo:
            print("Saldo insuficiente")
            return
        self.saldo -= valor


livros_l6 = [
    LivroL6("Python Basico", "Autor A", 120),
    LivroL6("Python Intermediario", "Autor B", 180),
    LivroL6("Python Pratico", "Autor C", 220),
]

for livro_l6 in livros_l6:
    livro_l6.resumo()


class AlunoL6:
    def __init__(self, nome, nota):
        self.nome = nome
        self.nota = nota

    def aprovado(self):
        return self.nota >= 6


a1_l6 = AlunoL6("Ana", 8)
a2_l6 = AlunoL6("Bruno", 5)
print(a1_l6.nome, "aprovado?", a1_l6.aprovado())
print(a2_l6.nome, "aprovado?", a2_l6.aprovado())

# =========================
# Licao 07 - Exercicios de funcoes
# =========================
def calcular_imc_l7(peso, altura):
    return peso / (altura * altura)


def status_aprovacao_l7(media_aluno):
    if media_aluno >= 7:
        return "Aprovado"
    if media_aluno >= 5:
        return "Recuperacao"
    return "Reprovado"


def contar_vogais_l7(texto):
    total_l7 = 0
    for letra_l7 in texto.lower():
        if letra_l7 in "aeiou":
            total_l7 += 1
    return total_l7


def converter_moeda_l7(valor, taxa=5.0):
    return valor * taxa


print("IMC:", calcular_imc_l7(70, 1.75))
print("Status:", status_aprovacao_l7(6.5))
print("Vogais:", contar_vogais_l7("Programacao em Python"))
print("Moeda padrao:", converter_moeda_l7(10))
print("Moeda taxa 5.4:", converter_moeda_l7(10, 5.4))

# =========================
# Licao 08 - Exercicios de estruturas
# =========================
alunos_l8 = [
    {"nome": "Ana", "nota": 8},
    {"nome": "Bruno", "nota": 5},
    {"nome": "Carla", "nota": 9},
    {"nome": "Diego", "nota": 6},
    {"nome": "Elisa", "nota": 4},
]

reprovados_l8 = []
for aluno_l8 in alunos_l8:
    if aluno_l8["nota"] < 6:
        reprovados_l8.append(aluno_l8["nome"])

maior_nota_l8 = alunos_l8[0]["nota"]
menor_nota_l8 = alunos_l8[0]["nota"]
soma_l8 = 0
aluno_maior_l8 = alunos_l8[0]["nome"]

for aluno_l8 in alunos_l8:
    nota_l8 = aluno_l8["nota"]
    soma_l8 += nota_l8
    if nota_l8 > maior_nota_l8:
        maior_nota_l8 = nota_l8
        aluno_maior_l8 = aluno_l8["nome"]
    if nota_l8 < menor_nota_l8:
        menor_nota_l8 = nota_l8

media_turma_l8 = soma_l8 / len(alunos_l8)
resumo_l8 = {
    "quantidade_alunos": len(alunos_l8),
    "maior_nota": maior_nota_l8,
    "menor_nota": menor_nota_l8,
    "media_turma": media_turma_l8,
}

print("Reprovados:", reprovados_l8)
print("Resumo:", resumo_l8)
print("Aluno com maior nota:", aluno_maior_l8)

# =========================
# Licao 09 - Exercicios erros e arquivos
# =========================
try:
    a_l9 = float(input("L9 - Digite o primeiro numero: "))
    b_l9 = float(input("L9 - Digite o segundo numero: "))
    print("Resultado da divisao:", a_l9 / b_l9)
except ValueError:
    print("Entrada invalida")
except ZeroDivisionError:
    print("Divisao por zero nao permitida")

texto_l9 = input("L9 - Digite um texto para o diario: ")
with open("diario.txt", "a", encoding="utf-8") as arquivo_l9:
    arquivo_l9.write(texto_l9 + "\n")

with open("diario.txt", "r", encoding="utf-8") as arquivo_l9:
    print(arquivo_l9.read())

with open("numeros.txt", "w", encoding="utf-8") as arquivo_l9_num:
    arquivo_l9_num.write("10\n20\n30\n")

soma_numeros_l9 = 0
with open("numeros.txt", "r", encoding="utf-8") as arquivo_l9_num:
    for linha_l9 in arquivo_l9_num:
        soma_numeros_l9 += int(linha_l9.strip())
print("Soma dos numeros:", soma_numeros_l9)


def ler_arquivo_seguro_l9(nome_arquivo):
    try:
        with open(nome_arquivo, "r", encoding="utf-8") as arquivo_l9_seg:
            return arquivo_l9_seg.read()
    except FileNotFoundError:
        return "Arquivo nao encontrado"


print(ler_arquivo_seguro_l9("arquivo_inexistente.txt"))

# =========================
# Licao 10 - Exercicio Integrador (resolvido)
# =========================
ARQUIVO_DESPESAS_L10 = "despesas.json"


def carregar_despesas_l10():
    try:
        with open(ARQUIVO_DESPESAS_L10, "r", encoding="utf-8") as arquivo_l10:
            return json.load(arquivo_l10)
    except FileNotFoundError:
        return []


def salvar_despesas_l10(despesas):
    with open(ARQUIVO_DESPESAS_L10, "w", encoding="utf-8") as arquivo_l10:
        json.dump(despesas, arquivo_l10, ensure_ascii=False, indent=2)


def adicionar_despesa_l10(despesas):
    descricao_l10 = input("Descricao: ")
    valor_texto_l10 = input("Valor: ")

    if descricao_l10 == "":
        print("Descricao obrigatoria.")
        return

    try:
        valor_l10 = float(valor_texto_l10)
        if valor_l10 <= 0:
            print("Valor deve ser maior que zero.")
            return
    except ValueError:
        print("Valor invalido. Digite numero.")
        return

    despesas.append({"descricao": descricao_l10, "valor": valor_l10})
    salvar_despesas_l10(despesas)
    print("Despesa adicionada com sucesso.")


def listar_despesas_l10(despesas):
    if len(despesas) == 0:
        print("Nenhuma despesa cadastrada.")
        return

    for i_l10 in range(len(despesas)):
        despesa_l10 = despesas[i_l10]
        print(i_l10 + 1, "-", despesa_l10["descricao"], "- R$", despesa_l10["valor"])


def total_gasto_l10(despesas):
    total_l10 = 0
    for despesa_l10 in despesas:
        total_l10 += despesa_l10["valor"]
    return total_l10


def remover_despesa_l10(despesas):
    if len(despesas) == 0:
        print("Nao ha despesas para remover.")
        return

    listar_despesas_l10(despesas)
    entrada_l10 = input("Numero da despesa para remover: ")

    if entrada_l10.isdigit() == False:
        print("Digite apenas numeros.")
        return

    posicao_l10 = int(entrada_l10)
    if posicao_l10 < 1 or posicao_l10 > len(despesas):
        print("Numero invalido.")
        return

    removida_l10 = despesas.pop(posicao_l10 - 1)
    salvar_despesas_l10(despesas)
    print("Despesa removida:", removida_l10["descricao"])


despesas_l10 = carregar_despesas_l10()

while True:
    print("\n===== DESPESAS =====")
    print("1 - Adicionar despesa")
    print("2 - Listar despesas")
    print("3 - Mostrar total gasto")
    print("4 - Remover despesa")
    print("5 - Sair")

    opcao_l10 = input("Escolha: ")

    if opcao_l10 == "1":
        adicionar_despesa_l10(despesas_l10)
    elif opcao_l10 == "2":
        listar_despesas_l10(despesas_l10)
    elif opcao_l10 == "3":
        print("Total gasto: R$", total_gasto_l10(despesas_l10))
    elif opcao_l10 == "4":
        remover_despesa_l10(despesas_l10)
    elif opcao_l10 == "5":
        print("Encerrando controle de despesas.")
        break
    else:
        print("Opcao invalida.")
