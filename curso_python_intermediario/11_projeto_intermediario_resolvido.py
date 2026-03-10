# Modulo Intermediario - Licao 11: Projeto final (resolvido)
# Tema: Cadastro de contatos com menu
# Objetivo: juntar funcoes, while, lista, dicionario, try/except e JSON.

import json

ARQUIVO = "agenda.json"


def carregar_contatos():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []


def salvar_contatos(contatos):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(contatos, arquivo, ensure_ascii=False, indent=2)


def adicionar_contato(contatos):
    nome = input("Nome: ")
    telefone = input("Telefone: ")

    if nome == "" or telefone == "":
        print("Nome e telefone sao obrigatorios.")
        return

    contatos.append({"nome": nome, "telefone": telefone})
    salvar_contatos(contatos)
    print("Contato salvo.")


def listar_contatos(contatos):
    if len(contatos) == 0:
        print("Nenhum contato cadastrado.")
        return

    for i in range(len(contatos)):
        contato = contatos[i]
        print(i + 1, "-", contato["nome"], "-", contato["telefone"])


def remover_contato(contatos):
    if len(contatos) == 0:
        print("Lista vazia.")
        return

    listar_contatos(contatos)
    entrada = input("Numero para remover: ")

    try:
        pos = int(entrada)
        if pos < 1 or pos > len(contatos):
            print("Numero invalido.")
            return
        removido = contatos.pop(pos - 1)
        salvar_contatos(contatos)
        print("Removido:", removido["nome"])
    except ValueError:
        print("Digite um numero valido.")


contatos = carregar_contatos()

while True:
    print("\n===== AGENDA =====")
    print("1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Remover contato")
    print("4 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        adicionar_contato(contatos)
    elif opcao == "2":
        listar_contatos(contatos)
    elif opcao == "3":
        remover_contato(contatos)
    elif opcao == "4":
        print("Encerrando agenda.")
        break
    else:
        print("Opcao invalida.")
