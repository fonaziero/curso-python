# Modulo Intermediario - Licao 4: Arquivos JSON
# Objetivo: salvar e carregar dados estruturados.

import json

contatos = [
    {"nome": "Ana", "telefone": "1111-1111"},
    {"nome": "Bruno", "telefone": "2222-2222"}
]

# Salvar em JSON
with open("contatos.json", "w", encoding="utf-8") as arquivo:
    json.dump(contatos, arquivo, ensure_ascii=False, indent=2)

print("Arquivo contatos.json salvo.")

# Ler JSON
with open("contatos.json", "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

print("Contatos carregados:")
for contato in dados:
    print(contato["nome"], "-", contato["telefone"])

# CONCEITOS PRATICADOS: json.dump/json.load, lista de dicionarios
# EXERCICIOS
# 1) Adicione um terceiro contato na lista e salve novamente.
# 2) Mostre apenas os nomes dos contatos carregados.
# 3) Crie um JSON de produtos com nome e preco.
