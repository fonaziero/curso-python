# Guia de Terminologia Cybersecurity (resumo pratico)

## IOC (Indicator of Compromise)
- O que e: sinal de possivel comprometimento.
- Exemplo: IP suspeito, hash malicioso, tentativa repetida de login.

## Hardening
- O que e: processo de reduzir superficie de ataque.
- Exemplo: remover servicos desnecessarios, aplicar senha forte, atualizar sistema.

## SIEM
- O que e: plataforma para coletar, correlacionar e analisar logs de seguranca.
- Para que serve: detectar comportamentos suspeitos e gerar alertas.

## CVE
- O que e: identificador publico de vulnerabilidade conhecida.
- Exemplo: `CVE-2026-12345`.

## Vulnerabilidade
- O que e: fraqueza tecnica que pode ser explorada.
- Exemplo: software desatualizado.

## Ameaca
- O que e: evento/agente que pode explorar vulnerabilidade.
- Exemplo: malware, atacante, erro humano.

## Risco
- O que e: combinacao de probabilidade + impacto.
- Formula simples: risco = chance de acontecer x dano causado.

## Impacto
- O que e: tamanho do prejuizo se o incidente ocorrer.
- Pode afetar: financeiro, operacional, reputacao e legal.

## Probabilidade
- O que e: chance do incidente acontecer.
- Aumenta quando ha falhas sem controle.

## Mitigacao
- O que e: acao para reduzir risco.
- Exemplo: MFA, backup testado, segmentacao de rede.

## Patch management
- O que e: rotina de aplicacao de atualizacoes de seguranca.
- Objetivo: reduzir janela de exposicao.

## Menor privilegio (Least Privilege)
- O que e: cada usuario/processo recebe apenas o acesso necessario.
- Beneficio: limita dano em caso de comprometimento.

## Defesa em profundidade (Defense in Depth)
- O que e: uso de varias camadas de protecao.
- Exemplo: firewall + MFA + EDR + monitoramento de logs.

## Zero Trust
- O que e: modelo "nunca confiar, sempre verificar".
- Pratica: validar identidade e contexto em todo acesso.

## CIA (Confidencialidade, Integridade, Disponibilidade)
- Confidencialidade: so quem deve acessar pode ver os dados.
- Integridade: dados nao podem ser alterados sem autorizacao.
- Disponibilidade: sistema precisa estar acessivel quando necessario.

## Log de seguranca
- O que e: registro de eventos relevantes de autenticacao, acesso e erro.
- Uso: auditoria, investigacao e deteccao de incidentes.

## Baseline
- O que e: configuracao padrao segura usada como referencia.
- Uso: comparar ambiente atual com o esperado.

## Falso positivo
- O que e: alerta que parece incidente, mas nao e.
- Impacto: aumenta ruido e cansa equipe.

## Falso negativo
- O que e: incidente real que passou sem alerta.
- Impacto: risco alto, porque o problema nao foi detectado.

## Dica de estudo
- Sempre conecte termo com pratica:
  - IOC -> filtro de logs
  - Hardening -> checklist automatizado
  - Risco -> relatorio com prioridade
