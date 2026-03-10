# Modulo Cybersecurity - Licao 1: Fundamentos
# Objetivo: entender pilares de seguranca e boas praticas basicas.

# CONCEITOS PRATICADOS: CIA (confidencialidade, integridade, disponibilidade), risco, superficie de ataque

ativos = ["API", "Banco de Dados", "Servidor Web"]
ameacas = ["vazamento de credencial", "malware", "DDoS"]

print("Ativos criticos:")
for ativo in ativos:
    print("-", ativo)

print("\nAmeacas comuns:")
for ameaca in ameacas:
    print("-", ameaca)

# EXERCICIOS
# 1) Liste 3 ativos de um sistema ficticio.
# 2) Relacione uma ameaca para cada ativo.
# 3) Marque qual ativo tem maior impacto se ficar indisponivel.
