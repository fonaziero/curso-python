# Modulo Avancado - Licao 4: Iteradores personalizados
# Objetivo: criar objetos que funcionam com for.


class Contador:
    def __init__(self, inicio, fim):
        self.atual = inicio
        self.fim = fim

    def __iter__(self):
        return self

    def __next__(self):
        if self.atual > self.fim:
            raise StopIteration
        valor = self.atual
        self.atual += 1
        return valor


for valor in Contador(1, 4):
    print("Valor:", valor)

# CONCEITOS PRATICADOS: __iter__, __next__, StopIteration
# EXERCICIOS
# 1) Crie um iterador que percorre de 10 ate 15.
# 2) Crie um iterador que devolve apenas numeros impares em um intervalo.
# 3) Use seu iterador com list() para ver todos os valores.
