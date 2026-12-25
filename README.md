
# Análise de Notas

## Descrição

Este projeto tem como objetivo analisar notas de estudantes armazenadas em arquivos CSV.

O programa realiza a leitura e a validação dos registros, calcula estatísticas descritivas das notas válidas e informa a quantidade de registros descartados.

As estatísticas apresentadas são: quantidade de notas, média aritmética, menor nota, maior nota e número de aprovações, considerando nota mínima de aprovação igual a 6,0.

## Funcionamento

O programa é organizado em duas funções principais:

- **`extrair_notas(caminho)`**: lê o arquivo CSV, converte as notas para números, valida os valores e retorna uma lista de notas válidas e a quantidade de registros descartados.
- **`resumir_notas(notas)`**: recebe a lista de notas válidas e retorna um dicionário contendo as estatísticas calculadas.

A execução principal coordena as duas funções e apresenta os resultados no terminal.

## Formato dos dados

O programa aceita arquivos no formato `.csv`, com colunas separadas por vírgulas e codificação UTF-8.

É obrigatória a existência de uma coluna chamada `nota`. Outras colunas podem estar presentes.

As notas devem ser numéricas, utilizando ponto como separador decimal, e pertencer ao intervalo de 0 a 10, inclusive.

Registros com notas ausentes, valores não numéricos ou notas fora desse intervalo são descartados dos cálculos estatísticos.

### Exemplo de CSV válido

```csv
aluno,nota
Ana,8.0
Bruno,5.5
Carla,7.0
```

## Como executar

**Requisito:** Python instalado. O programa utiliza apenas a biblioteca padrão do Python.

1. Abra a pasta `Programa_1_Notas` no VS Code ou navegue até ela pelo terminal.
2. Coloque o arquivo CSV desejado nessa pasta.
3. No bloco principal de `analise_notas.py`, informe o nome do arquivo na chamada de `extrair_notas()`.
4. Execute o programa com:

```bash
python analise_notas.py
```

O terminal exibirá um dicionário com as estatísticas das notas válidas e a quantidade de registros descartados.

### Executando os testes

O arquivo `testes.py` contém testes automatizados com `assert`, utilizados para comparar os resultados das funções com valores previamente conhecidos.

Para executá-los:

```bash
python testes.py
```

Se todos os testes passarem, os comandos `assert` não apresentam mensagens de erro. Caso alguma comparação falhe, o Python apresenta um `AssertionError`.

## Limitações

- O programa aceita apenas arquivos CSV com separador de colunas por vírgula.
- É necessária uma coluna denominada exatamente `nota`; a ausência dessa coluna ainda não possui tratamento específico.
- Arquivos inexistentes ou caminhos incorretos ainda não possuem tratamento específico.
- O caminho do CSV precisa ser informado diretamente no código; não existe uma interface para selecionar arquivos.
- Os resultados são exibidos no terminal e não são exportados automaticamente para outro arquivo.
- Os testes implementados cobrem casos básicos, mas ainda podem ser ampliados.

## Tecnologias utilizadas

- Python
- Biblioteca padrão `csv`
- Testes com `assert`

## Objetivo de aprendizado

Este projeto foi desenvolvido como exercício de programação em Python, com foco em decomposição de problemas, organização de funções, leitura e validação de dados, tratamento de exceções, testes automatizados e refatoração.

## Melhorias futuras

- Permitir que o usuário escolha o arquivo CSV pelo terminal.
