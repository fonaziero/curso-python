# Modulo Avancado - Licao 11: Projeto final (resolvido)
# Tema: Mini sistema de biblioteca

import json
from dataclasses import dataclass, asdict

ARQUIVO = "biblioteca.json"


@dataclass
class Livro:
    titulo: str
    autor: str
    ano: int
    emprestado: bool = False


def log_operacao(funcao):
    def interna(*args, **kwargs):
        print(f"[LOG] Iniciando {funcao.__name__}")
        resultado = funcao(*args, **kwargs)
        print(f"[LOG] Finalizando {funcao.__name__}")
        return resultado

    return interna


def carregar_livros():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            return [Livro(**item) for item in dados]
    except FileNotFoundError:
        return []


def salvar_livros(livros):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump([asdict(l) for l in livros], arquivo, ensure_ascii=False, indent=2)


@log_operacao
def cadastrar_livro(livros):
    titulo = input("Titulo: ").strip()
    autor = input("Autor: ").strip()
    ano_texto = input("Ano: ").strip()

    if titulo == "" or autor == "" or ano_texto == "":
        print("Campos obrigatorios.")
        return

    if ano_texto.isdigit() == False:
        print("Ano invalido.")
        return

    livro = Livro(titulo=titulo, autor=autor, ano=int(ano_texto), emprestado=False)
    livros.append(livro)
    salvar_livros(livros)
    print("Livro cadastrado.")


@log_operacao
def listar_livros(livros):
    if len(livros) == 0:
        print("Nenhum livro cadastrado.")
        return

    for i in range(len(livros)):
        livro = livros[i]
        status = "Emprestado" if livro.emprestado else "Disponivel"
        print(i + 1, "-", livro.titulo, "|", livro.autor, "|", livro.ano, "|", status)


@log_operacao
def emprestar_livro(livros):
    if len(livros) == 0:
        print("Nao ha livros cadastrados.")
        return

    listar_livros(livros)
    entrada = input("Numero do livro para emprestar: ")
    if entrada.isdigit() == False:
        print("Digite apenas numero.")
        return

    pos = int(entrada)
    if pos < 1 or pos > len(livros):
        print("Numero invalido.")
        return

    livro = livros[pos - 1]
    if livro.emprestado:
        print("Livro ja esta emprestado.")
        return

    livro.emprestado = True
    salvar_livros(livros)
    print("Livro emprestado com sucesso.")


@log_operacao
def devolver_livro(livros):
    if len(livros) == 0:
        print("Nao ha livros cadastrados.")
        return

    listar_livros(livros)
    entrada = input("Numero do livro para devolver: ")
    if entrada.isdigit() == False:
        print("Digite apenas numero.")
        return

    pos = int(entrada)
    if pos < 1 or pos > len(livros):
        print("Numero invalido.")
        return

    livro = livros[pos - 1]
    if livro.emprestado == False:
        print("Livro ja esta disponivel.")
        return

    livro.emprestado = False
    salvar_livros(livros)
    print("Livro devolvido com sucesso.")


livros = carregar_livros()

while True:
    print("\n===== BIBLIOTECA =====")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Emprestar livro")
    print("4 - Devolver livro")
    print("5 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar_livro(livros)
    elif opcao == "2":
        listar_livros(livros)
    elif opcao == "3":
        emprestar_livro(livros)
    elif opcao == "4":
        devolver_livro(livros)
    elif opcao == "5":
        print("Encerrando biblioteca.")
        break
    else:
        print("Opcao invalida.")
