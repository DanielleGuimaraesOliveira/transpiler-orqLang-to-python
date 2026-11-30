# Relatório Final — Compilador OrqLang

## 1. Identificação dos integrantes

- **Integrante 1:** [Danielle Guimaraes Cruz de Oliveira] — Matrícula: [2320336]
- **Integrante 2:** [Matheus da Silva Oliveira] — Matrícula: [2320452]

## 2. Introdução

O projeto consiste no desenvolvimento de um compilador para a linguagem OrqLang, utilizando Python e a biblioteca PLY (Python Lex-Yacc).

O compilador recebe arquivos com extensão `.orq`, realiza a análise léxica e sintática, constrói uma Árvore Sintática Abstrata (AST) e, por fim, gera um código equivalente em Python.

## 3. Gramática final

A gramática implementada contempla declarações de variáveis, chamadas de serviços, impressão, operações aritméticas, comparações, condicionais e estruturas de repetição.

A gramática pode ser resumida pelas seguintes produções:

```text
programa ::= INICIO comandos FIM

comandos ::= comando
           | comandos comando

comando ::= VAR ID = expr
          | IMPRIMIR expr
          | chamada_servico
          | SE expr ENTAO comandos FIM
          | SE expr ENTAO comandos SENAO comandos FIM
          | REPITA expr VEZES comandos FIM

chamada_servico ::= SERVICO ID ( argumentos_opcionais ) saida_opcional

argumentos_opcionais ::= argumentos
                       | ε

saida_opcional ::= -> ID
                 | ε

argumentos ::= expr
             | argumentos , expr

expr ::= comparacao

comparacao ::= soma
             | soma operador_comparacao soma

soma ::= termo
       | soma + termo
       | soma - termo

termo ::= unario
        | termo * unario
        | termo / unario

unario ::= - unario
         | atomo

atomo ::= ID
        | NUM
        | STR
        | VERDADEIRO
        | FALSO
        | ( expr )
```

A gramática utiliza níveis diferentes para expressões, garantindo a precedência dos operadores: multiplicação e divisão possuem prioridade sobre adição e subtração, enquanto as comparações são realizadas em um nível superior.

## 4. Decisões de tradução

A tradução é realizada a partir da AST construída pelo analisador sintático.

Cada tipo de comando possui uma função específica no gerador de código:

| OrqLang | Python |
|---|---|
| `VAR x = 10` | `x = 10` |
| `IMPRIMIR x` | `print(x)` |
| `SE condição ENTAO` | `if condição:` |
| `SENAO` | `else:` |
| `REPITA 3 VEZES` | `for _ in range(3):` |
| `SERVICO nome()` | `servicos.nome()` |

As expressões são traduzidas recursivamente, preservando a estrutura das operações e utilizando parênteses para manter a ordem de avaliação.

Os valores booleanos são convertidos para `True` e `False`, enquanto os textos são representados utilizando a sintaxe de strings do Python.

Nas estruturas condicionais e de repetição, o gerador utiliza indentação de quatro espaços por nível, respeitando a sintaxe do Python.

## 5. Testes realizados

Foram elaborados testes para verificar as diferentes funcionalidades da linguagem.

Os testes contemplam:

- Declaração de variáveis e atribuição de valores.
- Utilização de números, textos e valores booleanos.
- Operações aritméticas e comparações.
- Estruturas condicionais com `SE` e `SENAO`.
- Condicionais aninhadas.
- Estruturas de repetição com `REPITA`.
- Chamadas de serviços com argumentos e atribuição de resultados.
- Identificação de caracteres inválidos.
- Identificação de estruturas sintaticamente incorretas.

Os testes válidos verificam a geração do código Python, enquanto os testes inválidos verificam o reconhecimento de entradas que não seguem as regras da linguagem.

## 6. Limitações

A implementação apresenta algumas limitações:

- Não possui uma etapa independente de análise semântica.
- Não realiza verificação completa de variáveis declaradas ou de tipos de dados.
- O tratamento de erros sintáticos apresenta mensagens, mas não implementa recuperação avançada de erros.
- A estrutura de repetição utiliza `range()` do Python, sem validação explícita de que a quantidade seja um inteiro não negativo.

## 7. Conclusão

O projeto implementa as principais etapas de um compilador, desde a identificação dos tokens até a geração de código em Python.

A utilização da AST permite separar a análise sintática da geração de código, tornando a implementação mais organizada e facilitando a tradução dos comandos da OrqLang.

Os testes desenvolvidos permitem avaliar as funcionalidades implementadas e identificar limitações que podem ser aprimoradas em versões futuras.