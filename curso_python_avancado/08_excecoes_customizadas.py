# Modulo Avancado - Licao 8: Excecoes customizadas
# Objetivo: criar erros de dominio para validar regras de negocio.


class SaldoInsuficienteError(Exception):
    pass


class Conta:
    def __init__(self, saldo):
        self.saldo = saldo

    def sacar(self, valor):
        if valor > self.saldo:
            raise SaldoInsuficienteError("Saldo insuficiente para saque")
        self.saldo -= valor
        return self.saldo


conta = Conta(100)
try:
    conta.sacar(150)
except SaldoInsuficienteError as erro:
    print("Erro:", erro)

# CONCEITOS PRATICADOS: excecao customizada, raise, try/except
# EXERCICIOS
# 1) Crie excecao customizada para idade invalida.
# 2) Valide idade em uma funcao de cadastro.
# 3) Trate a excecao com try/except e mostre mensagem amigavel.
