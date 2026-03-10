# Modulo Bibliotecas - Licao 8: logging e configparser
# Objetivo: registrar eventos e ler configuracoes de arquivo.

import logging
import configparser

logging.basicConfig(filename="app.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logging.info("Aplicacao iniciada")

config = configparser.ConfigParser()
config["APP"] = {"nome": "MeuSistema", "versao": "1.0"}

with open("config.ini", "w", encoding="utf-8") as arquivo:
    config.write(arquivo)

config_lida = configparser.ConfigParser()
config_lida.read("config.ini", encoding="utf-8")

print("Nome app:", config_lida["APP"]["nome"])
print("Versao:", config_lida["APP"]["versao"])

# CONCEITOS PRATICADOS: logging, configparser, arquivos de configuracao
# EXERCICIOS
# 1) Grave log de erro com logging.error().
# 2) Adicione secao [DATABASE] no config.ini.
# 3) Leia e mostre host e porta da secao DATABASE.
