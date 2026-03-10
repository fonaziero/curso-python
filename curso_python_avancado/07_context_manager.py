# Modulo Avancado - Licao 7: Context manager
# Objetivo: controlar abertura/fechamento de recursos com with.

from contextlib import contextmanager


@contextmanager
def arquivo_temporario(nome_arquivo):
    arquivo = open(nome_arquivo, "w", encoding="utf-8")
    try:
        yield arquivo
    finally:
        arquivo.close()
        print("Arquivo fechado com seguranca.")


with arquivo_temporario("saida_contexto.txt") as arq:
    arq.write("Teste de context manager\n")

# CONCEITOS PRATICADOS: context manager, with, liberacao de recurso
# EXERCICIOS
# 1) Crie um context manager para medir tempo de um bloco.
# 2) Crie um context manager que registra inicio/fim de operacao.
# 3) Use with em 2 blocos diferentes.
