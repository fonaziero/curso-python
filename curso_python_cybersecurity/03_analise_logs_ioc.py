# Modulo Cybersecurity - Licao 3: Analise de logs e IOC
# Objetivo: detectar indicadores simples de comprometimento.

# CONCEITOS PRATICADOS: parsing de log, IOC basico, filtro por palavra-chave

logs = [
    "2026-03-10 10:00:01 INFO login sucesso usuario=ana",
    "2026-03-10 10:05:44 WARN tentativas falhas usuario=admin",
    "2026-03-10 10:07:12 ALERT acesso bloqueado ip=10.10.10.5",
    "2026-03-10 10:09:55 INFO logout usuario=ana",
]

palavras_ioc = ["ALERT", "falhas", "bloqueado"]

print("Eventos suspeitos:")
for linha in logs:
    if any(chave in linha for chave in palavras_ioc):
        print(linha)

# EXERCICIOS
# 1) Adicione novos eventos e teste o filtro.
# 2) Conte quantos eventos suspeitos apareceram.
# 3) Separe eventos por nivel (INFO/WARN/ALERT).
