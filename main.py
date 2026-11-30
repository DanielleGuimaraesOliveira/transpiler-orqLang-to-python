
import sys
import os
import lexico
import sintatico
import gerador


def compilar(arquivo_orq):
    with open(arquivo_orq, "r", encoding="utf-8") as arquivo:
        codigo_orq = arquivo.read()

    print("=== ANALISE LEXICA ===")
    lexico.lexer.lineno = 1
    lexico.lexer.input(codigo_orq)

    while True:
        token = lexico.lexer.token()

        if not token:
            break

        print(token)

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

    print("\n=== GERACAO DE CODIGO ===")

    codigo_python = gerador.gerar_codigo(ast)

    print(codigo_python)

    nome_saida = os.path.splitext(arquivo_orq)[0] + ".py"

    with open(nome_saida, "w", encoding="utf-8") as arquivo:
        arquivo.write(codigo_python)

    print(f"\nArquivo gerado: {nome_saida}")


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Uso: python main.py arquivo.orq")
        sys.exit(1)

    compilar(sys.argv[1])
