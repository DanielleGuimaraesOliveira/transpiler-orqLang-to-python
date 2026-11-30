
import sys
import os
import lexico
import sintatico
import gerador


def compilar(arquivo_orq):

    # 1. Ler o arquivo OrqLang
    with open(arquivo_orq, "r", encoding="utf-8") as arquivo:
        codigo_orq = arquivo.read()

    # 2. Análise léxica
    print("=== ANALISE LEXICA ===")

    lexico.lexer.lineno = 1
    lexico.lexer.input(codigo_orq)

    while True:
        token = lexico.lexer.token()

        if not token:
            break

        print(token)

    # 3. Análise sintática
    print("\n=== ANALISE SINTATICA ===")

    lexico.lexer.lineno = 1

    ast = sintatico.parser.parse(
        codigo_orq,
        lexer=lexico.lexer
    )

    if ast is None:
        print("Erro: programa invalido.")
        return

    print("\n=== AST ===")
    print(ast)

    # 4. Geração de código Python
    print("\n=== GERACAO DE CODIGO ===")

    codigo_python = gerador.gerar_codigo(ast)

    print(codigo_python)

    # 5. Salvar o arquivo Python
    nome_saida = os.path.splitext(arquivo_orq)[0] + ".py"

    with open(nome_saida, "w", encoding="utf-8") as arquivo:
        arquivo.write(codigo_python)

    print(f"\nArquivo gerado: {nome_saida}")


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Uso: python main.py arquivo.orq")
        sys.exit(1)

    compilar(sys.argv[1])
