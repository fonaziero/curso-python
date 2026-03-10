# Guia de Bibliotecas Python (para que serve cada uma)

## datetime
- Para que serve: trabalhar com data e hora.
- Uso comum: pegar data atual, calcular diferenca de datas, formatar data.

## os
- Para que serve: interagir com sistema operacional.
- Uso comum: diretorio atual, variaveis de ambiente, comandos do sistema.

## pathlib
- Para que serve: manipular caminhos de forma moderna e simples.
- Uso comum: criar caminho de arquivo, verificar se existe, juntar pastas.

## requests
- Para que serve: fazer requisicoes HTTP (consumir API).
- Uso comum: buscar dados em servicos web.

## json
- Para que serve: ler/salvar dados em formato JSON.
- Uso comum: configuracoes e troca de dados com APIs.

## csv
- Para que serve: ler/salvar planilhas simples (texto separado por virgula).
- Uso comum: exportacao/importacao de dados tabulares.

## numpy
- Para que serve: computacao numerica rapida com arrays.
- Uso comum: operacoes matematicas, estatistica, preparacao de dados.

## pandas
- Para que serve: analise de dados em tabelas (DataFrame).
- Uso comum: filtros, agrupamentos, leitura de CSV/Excel.

## matplotlib
- Para que serve: gerar graficos.
- Uso comum: linha, barras, dispersao para visualizar dados.

## sqlite3
- Para que serve: banco de dados local sem servidor.
- Uso comum: salvar dados da aplicacao em arquivo `.db`.

## logging
- Para que serve: registrar eventos do sistema.
- Uso comum: logs de erro, informacao e depuracao.

## configparser
- Para que serve: ler/salvar configuracoes em `.ini`.
- Uso comum: separar parametros de configuracao do codigo.

## argparse
- Para que serve: receber argumentos via linha de comando.
- Uso comum: scripts que aceitam opcoes (`--arquivo`, `--modo`).

## subprocess
- Para que serve: executar comandos/programas externos.
- Uso comum: rodar comandos do sistema e capturar saida.

## Quando usar qual
- API externa: `requests` + `json`
- Analise de tabela: `pandas` (+ `numpy`)
- Grafico: `matplotlib`
- Banco local: `sqlite3`
- Script profissional de terminal: `argparse` + `logging`
