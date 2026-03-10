# Projeto Final (resolvido)
# Objetivo: praticar input, if, while, lista e funcao no mesmo programa.


def mostrar_menu():
    print("\n===== MENU =====")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")


def adicionar_tarefa(lista_tarefas):
    tarefa = input("Digite uma tarefa: ")
    if tarefa == "":
        print("Tarefa vazia nao pode.")
    else:
        lista_tarefas.append(tarefa)
        print("Tarefa adicionada com sucesso.")


def listar_tarefas(lista_tarefas):
    if len(lista_tarefas) == 0:
        print("Nenhuma tarefa cadastrada.")
    else:
        print("\nSuas tarefas:")
        for i in range(len(lista_tarefas)):
            print(i + 1, "-", lista_tarefas[i])


def remover_tarefa(lista_tarefas):
    if len(lista_tarefas) == 0:
        print("Nao ha tarefas para remover.")
        return

    listar_tarefas(lista_tarefas)
    posicao_texto = input("Digite o numero da tarefa para remover: ")

    if posicao_texto.isdigit() == False:
        print("Digite apenas numeros.")
        return

    posicao = int(posicao_texto)

    if posicao < 1 or posicao > len(lista_tarefas):
        print("Numero invalido.")
    else:
        removida = lista_tarefas.pop(posicao - 1)
        print("Tarefa removida:", removida)


# Lista principal do programa.
tarefas = []

# while: repete ate a pessoa escolher sair.
while True:
    mostrar_menu()
    opcao = input("Escolha uma opcao: ")

    # if/elif/else para decidir o que fazer.
    if opcao == "1":
        adicionar_tarefa(tarefas)
    elif opcao == "2":
        listar_tarefas(tarefas)
    elif opcao == "3":
        remover_tarefa(tarefas)
    elif opcao == "4":
        print("Encerrando programa. Ate mais!")
        break
    else:
        print("Opcao invalida. Tente novamente.")
