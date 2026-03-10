# Licao 8: Funcoes
# Objetivo: criar blocos de codigo reutilizaveis.

# Esta funcao apenas mostra uma mensagem.
def saudacao():
    print("Ola! Bem-vindo(a) ao estudo de funcoes.")

# Esta funcao recebe um nome e mostra uma mensagem personalizada.
def saudacao_com_nome(nome):
    print("Ola,", nome)

# Esta funcao recebe 2 numeros e retorna a soma.
def somar(a, b):
    return a + b

saudacao()
saudacao_com_nome("Maria")

resultado = somar(10, 5)
print("Resultado da soma:", resultado)

# CONCEITOS PRATICADOS: def, parametros, retorno com return
# EXERCICIOS
# 1) Crie uma funcao que mostre "Estou aprendendo Python".
# 2) Crie uma funcao que receba idade e mostre: "Voce tem X anos".
# 3) Crie uma funcao multiplicar(a, b) que retorna a multiplicacao.
