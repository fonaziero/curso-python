# Modulo Bibliotecas - Licao 9: argparse e subprocess
# Objetivo: receber argumentos de linha de comando e executar comando externo.

import argparse
import subprocess

parser = argparse.ArgumentParser(description="Exemplo simples de argparse")
parser.add_argument("--nome", type=str, default="Visitante", help="Nome para saudacao")
args = parser.parse_args()

print("Ola,", args.nome)

resultado = subprocess.run(["python", "--version"], capture_output=True, text=True)
print("Versao Python:", resultado.stdout.strip() or resultado.stderr.strip())

# CONCEITOS PRATICADOS: argparse, subprocess, automacao por terminal
# EXERCICIOS
# 1) Adicione argumento --idade e mostre no terminal.
# 2) Execute comando de listar arquivos da pasta atual.
# 3) Trate erro quando comando externo falhar.
