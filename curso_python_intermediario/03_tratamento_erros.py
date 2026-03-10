# Modulo Intermediario - Licao 3: Tratamento de erros
# Objetivo: evitar que o programa quebre com entradas invalidas.


while True:
    entrada = input("Digite um numero inteiro (ou 'sair'): ")

    if entrada.lower() == "sair":
        print("Programa finalizado.")
        break

    try:
        numero = int(entrada)
        print("Numero digitado:", numero)
        print("Dobro:", numero * 2)
    except ValueError:
        print("Entrada invalida. Digite apenas numero inteiro.")

# CONCEITOS PRATICADOS: try/except, ValueError, loop de validacao
# EXERCICIOS
# 1) Peca 2 numeros e mostre a divisao entre eles usando try/except.
# 2) Trate o erro de divisao por zero (ZeroDivisionError).
# 3) Crie um loop que so termina quando o usuario digitar um numero valido.
