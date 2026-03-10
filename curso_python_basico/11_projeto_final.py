# Projeto Final (versao exercicio)
# Objetivo: praticar input, if, while, lista e funcao.
# CONCEITOS PRATICADOS: input, if/elif/else, while, lista, funcao, validacao
#
# Importante:
# - Este arquivo esta sem a solucao pronta.
# - Complete os TODOs.
# - A solucao completa esta em: 11_projeto_final_resolvido.py


def mostrar_menu():
    # TODO: mostrar as 4 opcoes do menu
    # 1 - Adicionar tarefa
    # 2 - Listar tarefas
    # 3 - Remover tarefa
    # 4 - Sair
    pass


def adicionar_tarefa(lista_tarefas):
    # TODO:
    # 1) pedir uma tarefa com input
    # 2) usar if para verificar se esta vazia
    # 3) se nao estiver vazia, adicionar na lista
    pass


def listar_tarefas(lista_tarefas):
    # TODO:
    # 1) usar if para verificar se a lista esta vazia
    # 2) se tiver tarefas, mostrar cada uma com numero
    pass


def remover_tarefa(lista_tarefas):
    # TODO:
    # 1) se lista vazia, avisar e voltar
    # 2) listar tarefas
    # 3) pedir o numero da tarefa para remover
    # 4) validar se digitou numero
    # 5) validar se o numero existe na lista
    # 6) remover com pop
    pass


# Lista principal do programa
tarefas = []

# TODO: criar um while True com menu
# Dica:
# - chamar mostrar_menu()
# - ler opcao com input
# - usar if/elif/else:
#   opcao "1" -> adicionar_tarefa(tarefas)
#   opcao "2" -> listar_tarefas(tarefas)
#   opcao "3" -> remover_tarefa(tarefas)
#   opcao "4" -> encerrar com break
#   qualquer outra -> mostrar "Opcao invalida"
