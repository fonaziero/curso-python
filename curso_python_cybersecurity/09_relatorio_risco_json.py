# Modulo Cybersecurity - Licao 9: Relatorio de risco em JSON
# Objetivo: estruturar achados com prioridade e recomendacao.

import json

# CONCEITOS PRATICADOS: modelagem de achados, prioridade de risco, exportacao JSON

achados = [
    {
        "id": 1,
        "titulo": "Senha fraca",
        "risco": "alto",
        "recomendacao": "Aplicar politica de senha forte",
    },
    {
        "id": 2,
        "titulo": "Sem backup validado",
        "risco": "medio",
        "recomendacao": "Testar restauracao mensalmente",
    },
]

with open("relatorio_risco.json", "w", encoding="utf-8") as arquivo:
    json.dump(achados, arquivo, ensure_ascii=False, indent=2)

print("Relatorio salvo em relatorio_risco.json")

# EXERCICIOS
# 1) Adicione um achado de risco baixo.
# 2) Conte quantos achados de risco alto existem.
# 3) Leia o JSON e mostre apenas titulo + risco.
