# Gabarito Cybersecurity - solucoes simples (Licoes 01 a 10)
# Dica: cada bloco usa nomes proprios por licao para facilitar estudo isolado.

import hashlib
import json
import os
import re
from datetime import datetime
import requests

# =========================
# Licao 01
# =========================
ativos_l1 = ["Web App", "Banco", "Painel Admin"]
ameacas_l1 = ["SQL Injection", "Credencial vazada", "DoS"]
impacto_critico_l1 = "Banco"

print("Ativos:", ativos_l1)
print("Ameacas:", ameacas_l1)
print("Ativo mais critico:", impacto_critico_l1)

# =========================
# Licao 02
# =========================
def sha256_arquivo_l2(caminho):
    sha = hashlib.sha256()
    with open(caminho, "rb") as arquivo:
        for bloco in iter(lambda: arquivo.read(4096), b""):
            sha.update(bloco)
    return sha.hexdigest()


with open("arquivo_teste.txt", "w", encoding="utf-8") as arq:
    arq.write("versao 1")

h1_l2 = sha256_arquivo_l2("arquivo_teste.txt")

with open("arquivo_teste.txt", "w", encoding="utf-8") as arq:
    arq.write("versao 2")

h2_l2 = sha256_arquivo_l2("arquivo_teste.txt")
print("Alterou?", h1_l2 != h2_l2)

# =========================
# Licao 03
# =========================
logs_l3 = [
    "INFO login ok",
    "WARN tentativas falhas",
    "ALERT ataque detectado",
]

suspeitos_l3 = [linha for linha in logs_l3 if "WARN" in linha or "ALERT" in linha or "falhas" in linha]
print("Suspeitos:", suspeitos_l3)
print("Quantidade suspeitos:", len(suspeitos_l3))

# =========================
# Licao 04
# =========================
def senha_forte_l4(senha):
    return len(senha) >= 8


def usuario_sanitizado_l4(usuario):
    return re.sub(r"[^a-zA-Z0-9_.-]", "", usuario)


print("Senha forte?", senha_forte_l4("abc12345"))
print("Usuario limpo:", usuario_sanitizado_l4("admin<script>"))

# =========================
# Licao 05
# =========================
os.environ["DB_USER"] = "admin_local"
os.environ["DB_PASS"] = "segredo_super"

usuario_l5 = os.getenv("DB_USER")
senha_l5 = os.getenv("DB_PASS")

print("DB_USER:", usuario_l5)
print("Tamanho DB_PASS:", len(senha_l5) if senha_l5 else 0)

# =========================
# Licao 06
# =========================
def registrar_erro_log_l6(msg):
    with open("security.log", "a", encoding="utf-8") as log:
        log.write(f"{datetime.now().isoformat()} ERRO {msg}\n")


url_1_l6 = "https://jsonplaceholder.typicode.com/posts/1"
url_2_l6 = "https://jsonplaceholder.typicode.com/users/1"

try:
    r1_l6 = requests.get(url_1_l6, timeout=8)
    r1_l6.raise_for_status()
    d1_l6 = r1_l6.json()
    print("Post:", d1_l6["id"], "| Titulo:", d1_l6["title"])

    r2_l6 = requests.get(url_2_l6, timeout=8)
    r2_l6.raise_for_status()
    d2_l6 = r2_l6.json()
    print("Usuario:", d2_l6["name"], "| Email:", d2_l6["email"])
except requests.Timeout:
    registrar_erro_log_l6("timeout em requisicao HTTP")
    print("Timeout detectado")
except requests.RequestException as erro:
    registrar_erro_log_l6(f"erro HTTP: {erro}")
    print("Erro HTTP:", erro)

# =========================
# Licao 07
# =========================
# Exemplo didatico: carregar resultado de auditoria local de forma simulada.
portas_abertas_l7 = [80, 443]
with open("auditoria_portas.txt", "w", encoding="utf-8") as arq:
    for porta in portas_abertas_l7:
        arq.write(f"porta {porta} aberta\n")

print("Portas abertas:", portas_abertas_l7)

# =========================
# Licao 08
# =========================
itens_l8 = {
    "security.log existe": os.path.exists("security.log"),
    "backup existe": os.path.isdir("backup"),
    ".env existe": os.path.exists(".env"),
}

ok_l8 = sum(1 for v in itens_l8.values() if v)
percentual_l8 = (ok_l8 / len(itens_l8)) * 100
print("Conformidade:", f"{percentual_l8:.1f}%")

# =========================
# Licao 09
# =========================
achados_l9 = [
    {"id": 1, "titulo": "Senha fraca", "risco": "alto"},
    {"id": 2, "titulo": "Sem MFA", "risco": "medio"},
    {"id": 3, "titulo": "Banner exposto", "risco": "baixo"},
]

with open("relatorio_risco.json", "w", encoding="utf-8") as arquivo:
    json.dump(achados_l9, arquivo, ensure_ascii=False, indent=2)

alto_l9 = sum(1 for a in achados_l9 if a["risco"] == "alto")
print("Risco alto:", alto_l9)

# =========================
# Licao 10
# =========================
def nome_arquivo_seguro_l10(nome):
    return re.match(r"^[a-zA-Z0-9_.-]+$", nome) is not None


def registrar_log_l10(msg):
    with open("security.log", "a", encoding="utf-8") as log:
        log.write(f"{datetime.now().isoformat()} {msg}\n")


def salvar_relatorio_l10(dados):
    with open("relatorio_integrador.json", "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)


def calcular_hash_arquivo_l10(caminho):
    sha = hashlib.sha256()
    with open(caminho, "rb") as arquivo:
        for bloco in iter(lambda: arquivo.read(4096), b""):
            sha.update(bloco)
    return sha.hexdigest()


nome_l10 = "arquivo_entrada.txt"

with open(nome_l10, "w", encoding="utf-8") as arquivo:
    arquivo.write("dados de teste\n")

if nome_arquivo_seguro_l10(nome_l10):
    h_l10 = calcular_hash_arquivo_l10(nome_l10)
    registrar_log_l10(f"hash calculado para {nome_l10}")
    salvar_relatorio_l10({"arquivo": nome_l10, "hash": h_l10, "status": "ok"})
    print("Integrador concluido")
else:
    registrar_log_l10("nome de arquivo invalido")
    print("Nome invalido")
