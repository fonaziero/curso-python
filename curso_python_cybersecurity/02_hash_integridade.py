# Modulo Cybersecurity - Licao 2: Hash e integridade
# Objetivo: verificar se um arquivo foi alterado.

import hashlib

# CONCEITOS PRATICADOS: hash SHA-256, integridade de arquivo, comparacao de digest


def calcular_sha256(caminho_arquivo):
    sha = hashlib.sha256()
    with open(caminho_arquivo, "rb") as arquivo:
        for bloco in iter(lambda: arquivo.read(4096), b""):
            sha.update(bloco)
    return sha.hexdigest()


with open("integridade_exemplo.txt", "w", encoding="utf-8") as arq:
    arq.write("conteudo original\n")

hash_1 = calcular_sha256("integridade_exemplo.txt")
print("Hash inicial:", hash_1)

# EXERCICIOS
# 1) Altere o conteudo do arquivo e calcule novo hash.
# 2) Compare hash antigo e novo para detectar alteracao.
# 3) Crie funcao que retorne True se arquivo nao foi alterado.
