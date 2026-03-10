# Modulo Avancado - Licao 11: Projeto final (versao exercicio)
# Tema: Mini sistema de biblioteca
# Objetivo: integrar classes, JSON, decorators e filtros.
# CONCEITOS PRATICADOS: dataclass, decorator, JSON, funcoes, estado de objetos, menu
#
# Importante:
# - Este arquivo esta sem a solucao pronta.
# - Complete os TODOs.
# - A versao resolvida esta em: 11_projeto_avancado_resolvido.py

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
    # TODO: evoluir para imprimir logs de inicio e fim da funcao.
    # Versao minima para manter o arquivo executavel durante os exercicios.
    def interna(*args, **kwargs):
        return funcao(*args, **kwargs)

    return interna


def carregar_livros():
    # TODO: ler JSON e retornar lista de Livro
    pass


def salvar_livros(livros):
    # TODO: salvar lista de Livro em JSON
    pass


@log_operacao
def cadastrar_livro(livros):
    # TODO: pedir dados e cadastrar livro
    pass


@log_operacao
def listar_livros(livros):
    # TODO: mostrar livros numerados com status
    pass


@log_operacao
def emprestar_livro(livros):
    # TODO: selecionar livro e marcar emprestado=True
    pass


@log_operacao
def devolver_livro(livros):
    # TODO: selecionar livro e marcar emprestado=False
    pass


# TODO:
# 1) carregar livros
# 2) criar menu while True
# 3) opcoes: cadastrar, listar, emprestar, devolver, sair
