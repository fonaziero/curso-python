# Modulo Bibliotecas - Licao 1: datetime, os e pathlib
# Objetivo: trabalhar com data/hora e caminhos de arquivo.

from datetime import datetime
from pathlib import Path
import os

agora = datetime.now()
print("Data e hora atual:", agora)
print("Ano:", agora.year)

pasta_atual = Path.cwd()
print("Pasta atual (pathlib):", pasta_atual)
print("Pasta atual (os):", os.getcwd())

arquivo_exemplo = pasta_atual / "exemplo.txt"
print("Caminho do arquivo exemplo:", arquivo_exemplo)

# CONCEITOS PRATICADOS: datetime, os, pathlib, caminhos
# EXERCICIOS
# 1) Mostre apenas dia, mes e ano atuais.
# 2) Crie um Path para um arquivo chamado "dados.txt".
# 3) Verifique se esse arquivo existe com .exists().
