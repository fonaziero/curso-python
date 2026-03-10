# Modulo Cybersecurity - Licao 7: Auditoria de portas (localhost)
# Objetivo: verificar portas abertas no proprio ambiente local.

import socket

# CONCEITOS PRATICADOS: socket, verificacao de porta, auditoria local autorizada


def porta_aberta(host, porta):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    resultado = sock.connect_ex((host, porta))
    sock.close()
    return resultado == 0


host = "127.0.0.1"
portas_teste = [22, 80, 443, 3306]

for porta in portas_teste:
    status = "aberta" if porta_aberta(host, porta) else "fechada"
    print(f"Porta {porta}: {status}")

# EXERCICIOS
# 1) Teste outras portas locais.
# 2) Salve resultado em arquivo txt.
# 3) Mostre apenas portas abertas em uma lista.
