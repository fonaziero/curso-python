# Modulo Intermediario - Licao 11: Projeto final (versao exercicio)
# Tema: Cadastro de contatos com menu
# Objetivo: juntar funcoes, while, lista, dicionario, try/except e JSON.
# CONCEITOS PRATICADOS: funcoes, while, lista de dicionarios, JSON, try/except, organizacao de fluxo
#
# Importante:
# - Este arquivo esta sem a solucao pronta.
# - Complete os TODOs.
# - A versao resolvida esta em: 11_projeto_intermediario_resolvido.py

import json

ARQUIVO = "agenda.json"


def carregar_contatos():
    # TODO:
    # 1) tentar abrir ARQUIVO no modo leitura
    # 2) usar json.load para retornar os contatos
    # 3) se arquivo nao existir, retornar []
    pass


def salvar_contatos(contatos):
    # TODO:
    # 1) abrir ARQUIVO no modo escrita
    # 2) salvar com json.dump(contatos, arquivo, ensure_ascii=False, indent=2)
    pass


def adicionar_contato(contatos):
    # TODO:
    # 1) pedir nome e telefone com input
    # 2) validar campos vazios
    # 3) adicionar dicionario na lista contatos
    # 4) salvar contatos no arquivo
    pass


def listar_contatos(contatos):
    # TODO:
    # 1) se lista vazia, mostrar aviso
    # 2) se tiver contatos, listar numerado (1, 2, 3...)
    pass


def remover_contato(contatos):
    # TODO:
    # 1) validar lista vazia
    # 2) mostrar contatos
    # 3) pedir numero para remover
    # 4) tratar erro com try/except ValueError
    # 5) validar faixa do numero
    # 6) remover com pop, salvar e mostrar nome removido
    pass


# TODO:
# 1) carregar contatos no inicio
# 2) criar while True com menu:
#    1 - Adicionar contato
#    2 - Listar contatos
#    3 - Remover contato
#    4 - Sair
# 3) usar if/elif/else para chamar as funcoes
# 4) sair com break quando opcao for "4"
