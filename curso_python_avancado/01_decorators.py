# Modulo Avancado - Licao 1: Decorators
# Objetivo: envolver funcoes para adicionar comportamento sem alterar a funcao original.


def log_execucao(funcao):
    def interna(*args, **kwargs):
        print(f"[LOG] Executando {funcao.__name__}")
        resultado = funcao(*args, **kwargs)
        print(f"[LOG] Finalizou {funcao.__name__}")
        return resultado

    return interna


@log_execucao
def saudacao(nome):
    return f"Ola, {nome}!"


print(saudacao("Ana"))

# CONCEITOS PRATICADOS: decorator, funcoes de ordem superior, wrapper
# EXERCICIOS
# 1) Crie um decorator que conte quantas vezes uma funcao foi chamada.
# 2) Crie um decorator que mede tempo de execucao de uma funcao.
# 3) Aplique um decorator em duas funcoes diferentes.
