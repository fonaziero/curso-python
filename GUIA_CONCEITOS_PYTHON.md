# Guia de Conceitos Python (por modulos)

Este guia explica os conceitos que estamos usando no basico, intermediario, avancado e no modulo de bibliotecas.

## Modulo Basico

### Variavel
- O que e: uma "caixinha" para guardar valor.
- Para que usamos: salvar informacoes para reutilizar depois.
- Exemplo: `nome = "Ana"`

### input e print
- `input`: recebe dado digitado pelo usuario.
- `print`: mostra resultado na tela.
- Para que usamos: interacao com quem usa o programa.

### if / elif / else
- O que e: estrutura de decisao.
- Para que usamos: escolher um caminho com base em condicao.

### for
- O que e: repeticao sobre sequencia.
- Para que usamos: percorrer listas, textos e intervalos (`range`).

### while
- O que e: repeticao enquanto a condicao for verdadeira.
- Para que usamos: criar menus que continuam ate o usuario decidir sair.

### Lista
- O que e: colecao ordenada de valores.
- Para que usamos: guardar varios itens (tarefas, nomes, notas).

### Dicionario
- O que e: estrutura de chave e valor.
- Para que usamos: representar dados com significado (ex: nome, idade, cidade).

### Funcao
- O que e: bloco de codigo reutilizavel.
- Para que usamos: evitar repeticao e deixar o codigo mais organizado.

### Arquivos TXT
- Para que usamos: salvar e ler informacoes no disco.
- Modos comuns: `"w"` (escrever), `"r"` (ler), `"a"` (adicionar).

## Modulo Intermediario

### Parametros e retorno em funcoes
- Para que usamos: criar funcoes mais flexiveis e reutilizaveis.
- Exemplo: parametro com valor padrao (`def saudacao(nome, idioma="pt")`).

### Estruturas combinadas (lista + dicionario)
- Para que usamos: modelar tabelas simples em memoria.
- Exemplo: lista de alunos com nome e nota.

### try / except
- O que e: tratamento de erros em tempo de execucao.
- Para que usamos: impedir quebra do programa com entrada invalida.

### JSON
- Para que usamos: salvar dados estruturados (listas/dicionarios) em arquivo.
- Muito usado em APIs e persistencia de dados simples.

### Classe e objeto
- Classe: molde com atributos e metodos.
- Objeto: instancia concreta desse molde.
- Para que usamos: organizar melhor o dominio do problema (Produto, Livro, Conta).

## Modulo Avancado

### Decorator
- O que e: funcao que "envolve" outra funcao.
- Para que usamos: adicionar comportamento (log, tempo, validacao) sem alterar a funcao original.

### Generator (`yield`)
- O que e: funcao que gera valores sob demanda.
- Para que usamos: economizar memoria e processar sequencias grandes.

### Comprehensions
- O que e: forma compacta de criar listas/dicionarios.
- Para que usamos: transformar e filtrar dados com codigo curto.

### Lambda
- O que e: funcao anonima curta.
- Para que usamos: ordenacoes e transformacoes simples em linha.

### Iterador personalizado (`__iter__`, `__next__`)
- Para que usamos: criar objetos que funcionam com `for`.

### Dataclass
- O que e: forma simples de criar classes focadas em dados.
- Para que usamos: reduzir codigo repetitivo em modelos.

### Heranca e polimorfismo
- Heranca: uma classe reaproveita outra.
- Polimorfismo: classes diferentes respondem ao mesmo metodo.
- Para que usamos: extensibilidade e codigo mais limpo.

### Context manager (`with`)
- Para que usamos: garantir fechamento de recurso (arquivo, conexao, etc.) com seguranca.

### Excecao customizada
- Para que usamos: representar erros especificos de negocio.

### Modulos e pacotes
- Modulo: arquivo `.py` reutilizavel.
- Pacote: pasta com modulos relacionados.
- Para que usamos: organizar projetos maiores.

## Modulo Bibliotecas

### datetime
- Para que usamos: datas, horarios e formatacao de tempo.

### os e pathlib
- Para que usamos: caminhos, pastas e interacao com sistema operacional.

### requests
- Para que usamos: consumir APIs HTTP.

### json e csv
- Para que usamos: troca e armazenamento de dados em formatos comuns.

### numpy
- Para que usamos: calculo numerico rapido com arrays.

### pandas
- Para que usamos: analise de dados tabulares com `DataFrame`.

### matplotlib
- Para que usamos: criar graficos para visualizar dados.

### sqlite3
- Para que usamos: banco de dados local sem servidor.

### logging
- Para que usamos: registrar eventos da aplicacao (info, erro, debug).

### configparser
- Para que usamos: ler e salvar configuracoes em `.ini`.

### argparse
- Para que usamos: criar scripts que recebem argumentos no terminal.

### subprocess
- Para que usamos: executar comandos/programas externos.

## Como pensar nos projetos
- Projeto basico: foco em fluxo (`input`, `if`, `while`, lista).
- Projeto intermediario: foco em organizacao (funcoes, classes, JSON, erros).
- Projeto avancado: foco em arquitetura (decorators, dataclass, validacoes, modulos).
- Projeto de bibliotecas: foco em ferramentas reais de mercado (dados, API, graficos, banco).

## Dica final
- Regra pratica: ler -> rodar -> alterar -> quebrar -> corrigir -> repetir.
