# Modulo Cybersecurity - Licao 11: Projeto final (versao exercicio)
# Tema: Monitoramento de eventos de seguranca
# Objetivo: integrar logs, IOC, risco e relatorio.
#
# Importante:
# - Este arquivo esta sem a solucao pronta.
# - Complete os TODOs.
# - A versao resolvida esta em: 11_projeto_monitoramento_seguro_resolvido.py

import json
from datetime import datetime

# CONCEITOS PRATICADOS: parsing de logs, IOC, classificacao de risco, exportacao JSON

ARQUIVO_LOG = "eventos_seguranca.log"
ARQUIVO_RELATORIO = "relatorio_monitoramento.json"
IOC_CHAVES = ["ALERT", "falhas", "bloqueado", "ataque", "erro auth"]


def carregar_eventos(caminho):
    # TODO: ler linhas do arquivo e retornar lista
    pass


def detectar_eventos_suspeitos(eventos):
    # TODO: filtrar eventos que contenham IOC_CHAVES
    pass


def classificar_risco(evento):
    # TODO: retornar "alto", "medio" ou "baixo" conforme palavras no evento
    pass


def gerar_relatorio(eventos_suspeitos):
    # TODO: montar lista com data, evento, risco e recomendacao
    pass


def salvar_relatorio(relatorio, caminho):
    # TODO: salvar em JSON com indentacao
    pass


# TODO:
# 1) carregar eventos
# 2) detectar suspeitos
# 3) gerar relatorio
# 4) salvar relatorio
# 5) exibir resumo no terminal
