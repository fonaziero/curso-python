# Modulo Cybersecurity - Licao 4: Validacao e sanitizacao
# Objetivo: reduzir risco com entradas invalidadas.

import re

# CONCEITOS PRATICADOS: validacao por regex, whitelist, sanitizacao


def email_valido(email):
    padrao = r"^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}$"
    return re.match(padrao, email) is not None


def sanitizar_nome(nome):
    permitido = re.sub(r"[^a-zA-Z0-9 _-]", "", nome)
    return permitido.strip()


entrada_email = "usuario@empresa.com"
entrada_nome = "ana<script>"

print("Email valido?", email_valido(entrada_email))
print("Nome sanitizado:", sanitizar_nome(entrada_nome))

# EXERCICIOS
# 1) Valide senha com minimo de 8 caracteres.
# 2) Bloqueie caracteres perigosos em campo de usuario.
# 3) Crie funcao que valide telefone no formato (xx)xxxxx-xxxx.
