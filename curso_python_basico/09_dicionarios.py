# Licao 9: Dicionarios (bem basico)
# Objetivo: guardar dados com chave e valor.

pessoa = {
    "nome": "Ana",
    "idade": 25,
    "cidade": "Sao Paulo"
}

print("Dicionario completo:", pessoa)
print("Nome:", pessoa["nome"])
print("Idade:", pessoa["idade"])

# Adicionando nova informacao
pessoa["profissao"] = "Estudante"
print("Com profissao:", pessoa)

# Alterando valor
pessoa["idade"] = 26
print("Idade atualizada:", pessoa["idade"])

# CONCEITOS PRATICADOS: dicionario, chave/valor, atualizacao de dados
# EXERCICIOS
# 1) Crie um dicionario chamado carro com marca, modelo e ano.
# 2) Mostre apenas o modelo do carro.
# 3) Adicione a chave "cor" e mostre o dicionario final.
