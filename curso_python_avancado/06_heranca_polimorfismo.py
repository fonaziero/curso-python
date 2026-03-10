# Modulo Avancado - Licao 6: Heranca e polimorfismo
# Objetivo: reaproveitar codigo e tratar objetos por interface comum.


class Animal:
    def fazer_som(self):
        return "Som generico"


class Cachorro(Animal):
    def fazer_som(self):
        return "Au au"


class Gato(Animal):
    def fazer_som(self):
        return "Miau"


animais = [Cachorro(), Gato()]
for animal in animais:
    print(animal.fazer_som())

# CONCEITOS PRATICADOS: heranca, sobrescrita, polimorfismo
# EXERCICIOS
# 1) Crie classe Veiculo e subclasses Carro e Moto.
# 2) Em cada subclasse, sobrescreva metodo descricao().
# 3) Coloque os objetos em lista e percorra chamando descricao().
