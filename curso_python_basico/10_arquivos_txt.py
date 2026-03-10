# Licao 10: Arquivos TXT (ler e salvar texto)
# Objetivo: salvar informacoes em arquivo e depois ler.

# Salvando texto em um arquivo.
# "w" cria o arquivo (ou sobrescreve se ja existir).
with open("anotacoes.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Minha primeira anotacao em arquivo.\n")
    arquivo.write("Estou aprendendo Python passo a passo.\n")

print("Arquivo anotacoes.txt salvo com sucesso.")

# Lendo o arquivo salvo.
with open("anotacoes.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

print("Conteudo do arquivo:")
print(conteudo)

# CONCEITOS PRATICADOS: arquivos txt, with open, modos w/r/a
# EXERCICIOS
# 1) Crie um arquivo chamado "lista_compras.txt" e salve 3 itens.
# 2) Leia "lista_compras.txt" e mostre na tela.
# 3) Adicione uma nova linha no arquivo usando modo "a" (append).
