# Modulo Cybersecurity - Licao 11: Projeto final (resolvido)
# Tema: Monitoramento de eventos de seguranca

import json
from datetime import datetime

ARQUIVO_LOG = "eventos_seguranca.log"
ARQUIVO_RELATORIO = "relatorio_monitoramento.json"
IOC_CHAVES = ["ALERT", "falhas", "bloqueado", "ataque", "erro auth"]


def carregar_eventos(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return [linha.strip() for linha in arquivo if linha.strip()]


def detectar_eventos_suspeitos(eventos):
    suspeitos = []
    for evento in eventos:
        texto = evento.lower()
        if any(chave.lower() in texto for chave in IOC_CHAVES):
            suspeitos.append(evento)
    return suspeitos


def classificar_risco(evento):
    texto = evento.lower()
    if "ataque" in texto or "alert" in texto:
        return "alto"
    if "falhas" in texto or "erro auth" in texto:
        return "medio"
    return "baixo"


def recomendacao_por_risco(risco):
    if risco == "alto":
        return "Isolar origem, revisar logs e acionar resposta a incidentes"
    if risco == "medio":
        return "Reforcar monitoramento e revisar controles de acesso"
    return "Registrar evento e manter observacao"


def gerar_relatorio(eventos_suspeitos):
    relatorio = []
    data_execucao = datetime.now().isoformat(timespec="seconds")

    for evento in eventos_suspeitos:
        risco = classificar_risco(evento)
        relatorio.append(
            {
                "data_execucao": data_execucao,
                "evento": evento,
                "risco": risco,
                "recomendacao": recomendacao_por_risco(risco),
            }
        )

    return relatorio


def salvar_relatorio(relatorio, caminho):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(relatorio, arquivo, ensure_ascii=False, indent=2)


# Exemplo de log local para demonstracao (sem sobrescrever historico)
with open(ARQUIVO_LOG, "a", encoding="utf-8") as log:
    log.write("2026-03-10 11:01:00 INFO login sucesso usuario=ana\n")
    log.write("2026-03-10 11:03:21 WARN tentativas falhas usuario=admin\n")
    log.write("2026-03-10 11:05:09 ALERT ataque detectado ip=192.168.1.20\n")


eventos = carregar_eventos(ARQUIVO_LOG)
suspeitos = detectar_eventos_suspeitos(eventos)
relatorio = gerar_relatorio(suspeitos)
salvar_relatorio(relatorio, ARQUIVO_RELATORIO)

print("Total de eventos:", len(eventos))
print("Total suspeitos:", len(suspeitos))
print("Relatorio salvo em:", ARQUIVO_RELATORIO)
