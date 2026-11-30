# OrqLang — Compilador

## 1. Sobre o projeto

OrqLang é uma linguagem de programação desenvolvida em Python utilizando a biblioteca PLY (*Python Lex-Yacc*). O projeto implementa as etapas de análise léxica, análise sintática, construção de AST (*Abstract Syntax Tree*) e geração de código Python.

O compilador recebe um arquivo com extensão `.orq`, analisa suas instruções e gera um arquivo equivalente em Python (`.py`).

## 2. Estrutura do projeto

Os arquivos devem estar organizados da seguinte maneira:

```text
OrqLang/
│
├── main.py
├── lexico.py
├── sintatico.py
├── gerador.py
│
├── testes_orq/
│   ├── teste1.orq
│   ├── teste2.orq
│   └── ...
│
└── README.md
```

- **main.py:** integra as etapas do compilador e recebe o arquivo `.orq`.
- **lexico.py:** identifica palavras reservadas, identificadores, números, textos, operadores e símbolos.
- **sintatico.py:** verifica se as instruções seguem a gramática da linguagem e constrói a AST.
- **gerador.py:** percorre a AST e transforma os comandos OrqLang em instruções Python.
- **testes/:** contém os arquivos utilizados para testar o compilador.

## 3. Requisitos

Para executar o projeto, é necessário ter:

- Python 3 instalado.
- Biblioteca PLY.

Não são necessárias bibliotecas externas além da PLY para as etapas implementadas.

## 4. Instalação

### 4.1. Instalar o Python

Caso ainda não tenha o Python instalado, faça o download pelo site oficial:

https://www.python.org/downloads/

Durante a instalação no Windows, recomenda-se marcar a opção **Add Python to PATH**.

### 4.2. Instalar a biblioteca PLY

Abra o terminal na pasta do projeto e execute:

```bash
pip install ply
```

Para verificar se a instalação foi realizada corretamente:

```bash
python -c "import ply; print('PLY instalado com sucesso!')"
```

## 5. Como executar o compilador

O compilador recebe como argumento o caminho de um arquivo `.orq`.

No terminal, dentro da pasta do projeto, execute:

```bash
python main.py testes/teste1.orq
```

No Windows, também é possível utilizar:

```bash
python main.py testes\teste1.orq
```

Substitua `teste1.orq` pelo nome do arquivo que deseja compilar.

### 5.1. Etapas da compilação

Durante a execução, o compilador realiza as seguintes etapas:

1. **Análise léxica:** identifica e classifica os tokens presentes no código-fonte.
2. **Análise sintática:** verifica se a sequência de tokens segue a gramática da OrqLang.
3. **Construção da AST:** organiza os comandos em uma estrutura de árvore representada por tuplas e listas.
4. **Geração de código:** percorre a AST e converte as instruções para Python.
5. **Gravação do arquivo:** salva o código Python gerado em um arquivo com o mesmo nome do programa original.

O terminal apresenta os tokens identificados, a AST construída e o código Python gerado.

## 6. Arquivo gerado

Após a compilação, um arquivo `.py` será criado no mesmo diretório do arquivo `.orq`.

Por exemplo:

```text
testes/
├── teste1.orq
└── teste1.py
```

O arquivo Python gerado poderá ser executado com:

```bash
python testes/teste1.py
```

**Observação sobre serviços:** o gerador atual produz chamadas no formato `servicos.nome_servico(...)`. Portanto, programas que utilizam `SERVICO` dependem de um módulo Python chamado `servicos` disponível no ambiente de execução, com as funções correspondentes. Caso esse módulo não esteja disponível, será necessário configurá-lo ou ajustar a importação no código Python gerado.

## 7. Exemplo de programa OrqLang

Arquivo `exemplo.orq`:

```orq
INICIO
    VAR idade = 20
    VAR nome = "Maria"

    IMPRIMIR nome

    SE idade >= 18 ENTAO
        IMPRIMIR "Maior de idade"
    SENAO
        IMPRIMIR "Menor de idade"
    FIM

    REPITA 3 VEZES
        IMPRIMIR "Executando"
    FIM
FIM
```

Execução:

```bash
python main.py exemplo.orq
```

O compilador gera um arquivo `exemplo.py` contendo as instruções Python equivalentes.

## 8. Testes

Os arquivos de teste devem possuir a extensão `.orq` e podem ser executados individualmente pelo comando:

```bash
python main.py caminho/do/arquivo.orq
```

Recomenda-se testar:

- Declaração e atribuição de variáveis.
- Tipos numéricos, textos e booleanos.
- Operações aritméticas.
- Operações de comparação.
- Comandos condicionais (`SE` e `SENAO`).
- Condicionais aninhadas.
- Estruturas de repetição (`REPITA`).
- Chamadas de serviços.
- Programas com erros léxicos.
- Programas com erros sintáticos.

Os testes inválidos devem ser rejeitados pelo compilador, sem gerar um programa Python executável a partir de uma entrada incorreta.

## 9. Observações

- O arquivo de entrada deve possuir a extensão `.orq`.
- Os arquivos `main.py`, `lexico.py`, `sintatico.py` e `gerador.py` devem estar acessíveis no projeto.
- A biblioteca PLY deve estar instalada antes da execução.
- O código Python gerado é salvo automaticamente no diretório do arquivo de entrada.
- Chamadas de serviços dependem da disponibilidade das funções correspondentes no módulo `servicos`.

**Importante:** na implementação atual, o analisador léxico imprime o caractere inválido e continua a leitura, enquanto o analisador sintático imprime mensagens de erro. Para garantir a interrupção da compilação diante de qualquer erro, é necessário implementar o tratamento de erros com interrupção explícita antes da geração do código.

## 10. Resumo dos comandos

| Ação | Comando |
|---|---|
| Instalar PLY | `pip install ply` |
| Executar o compilador | `python main.py arquivo.orq` |
| Executar o Python gerado | `python arquivo.py` |

## 11. Tecnologias utilizadas

- **Python:** linguagem utilizada para implementar o compilador.
- **PLY:** biblioteca utilizada para construir os analisadores léxico e sintático.

