# Modulo Intermediario - Licao 1: Funcoes (nivel intermediario)
# Objetivo: praticar funcoes com parametros opcionais e retorno.


def calcular_desconto(valor, percentual=10):
    desconto = valor * (percentual / 100)
    total = valor - desconto
    return total


def formatar_nome(nome, sobrenome=""):
    if sobrenome == "":
        return nome.title()
    return (nome + " " + sobrenome).title()


print("Valor com desconto padrao (10%):", calcular_desconto(200))
print("Valor com desconto de 25%:", calcular_desconto(200, 25))
print("Nome formatado:", formatar_nome("maria"))
print("Nome completo:", formatar_nome("joao", "silva"))

# CONCEITOS PRATICADOS: funcoes com parametros padrao, retorno, validacao
# EXERCICIOS
# 1) Crie uma funcao media(n1, n2, n3) que retorne a media dos 3 numeros.
# 2) Crie uma funcao saudacao(nome, idioma="pt"):
#    - se idioma for "pt", retorne "Ola, <nome>"
#    - se idioma for "en", retorne "Hello, <nome>"
# 3) Crie uma funcao eh_par(numero) que retorne True ou False.
