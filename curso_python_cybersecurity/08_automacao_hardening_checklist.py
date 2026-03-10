# Modulo Cybersecurity - Licao 8: Automacao de hardening checklist
# Objetivo: verificar configuracoes basicas de seguranca local.

import os

# CONCEITOS PRATICADOS: checklist de hardening, automacao, verificacao de arquivos

itens = {
    "arquivo de log existe": os.path.exists("security.log"),
    "arquivo de configuracao existe": os.path.exists("config.ini"),
    "pasta backup existe": os.path.isdir("backup"),
}

print("Checklist de hardening:")
for nome_item, status in itens.items():
    print("-", nome_item, "=>", "OK" if status else "PENDENTE")

# EXERCICIOS
# 1) Adicione novo item: existencia de arquivo .env.
# 2) Conte quantos itens estao OK.
# 3) Gere um resumo final com percentual de conformidade.
