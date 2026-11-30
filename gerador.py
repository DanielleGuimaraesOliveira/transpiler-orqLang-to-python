
def gerar_codigo(ast):

    codigo = []
    for comando in ast:
        codigo.append(gerar_comando(comando))

    return "\n".join(codigo) + "\n"


def gerar_comando(comando, indentacao=0):

    espacos = "    " * indentacao
    tipo = comando[0]

    if tipo == "VAR":
        nome = comando[1]
        valor = gerar_expr(comando[2])

        return f"{espacos}{nome} = {valor}"

    elif tipo == "IMPRIMIR":
        valor = gerar_expr(comando[1])

        return f"{espacos}print({valor})"

    elif tipo == "SERVICO":
        return gerar_servico(comando, indentacao)

    elif tipo == "SE":
        return gerar_se(comando, indentacao)

    elif tipo == "REPITA":
        return gerar_repita(comando, indentacao)

    else:
        raise ValueError(f"Comando desconhecido: {tipo}")


def gerar_expr(expr):

    tipo = expr[0]

    if tipo == "ID":
        return expr[1]

    elif tipo == "NUM":
        return repr(expr[1])

    elif tipo == "STR":
        return repr(expr[1])

    elif tipo == "BOOLEANO":
        return "True" if expr[1] else "False"

    elif tipo == "OPERACAO":
        operador = expr[1]
        esquerda = gerar_expr(expr[2])
        direita = gerar_expr(expr[3])

        return f"({esquerda} {operador} {direita})"

    elif tipo == "COMPARACAO":
        operador = expr[1]
        esquerda = gerar_expr(expr[2])
        direita = gerar_expr(expr[3])

        return f"({esquerda} {operador} {direita})"

    elif tipo == "NEGATIVO":
        valor = gerar_expr(expr[1])

        return f"(-{valor})"

    else:
        raise ValueError(f"Expressão desconhecida: {tipo}")


def gerar_servico(comando, indentacao=0):

    espacos = "    " * indentacao

    nome_servico = comando[1]
    argumentos = comando[2]
    saida = comando[3]

    argumentos_python = [
        gerar_expr(argumento)
        for argumento in argumentos
    ]

    argumentos_texto = ", ".join(argumentos_python)

    chamada = f"servicos.{nome_servico}({argumentos_texto})"

    if saida is not None:
        return f"{espacos}{saida} = {chamada}"

    return f"{espacos}{chamada}"


def gerar_se(comando, indentacao=0):
   
    espacos = "    " * indentacao

    condicao = gerar_expr(comando[1])
    comandos_se = comando[2]
    comandos_senao = comando[3]

    resultado = []

    resultado.append(f"{espacos}if {condicao}:")

    for cmd in comandos_se:
        resultado.append(
            gerar_comando(cmd, indentacao + 1)
        )

    if comandos_senao is not None:

        resultado.append(f"{espacos}else:")

        for cmd in comandos_senao:
            resultado.append(
                gerar_comando(cmd, indentacao + 1)
            )

    return "\n".join(resultado)


def gerar_repita(comando, indentacao=0):
    espacos = "    " * indentacao

    quantidade = gerar_expr(comando[1])
    comandos = comando[2]

    resultado = []

    resultado.append(
        f"{espacos}for _ in range({quantidade}):"
    )

    for cmd in comandos:
        resultado.append(
            gerar_comando(cmd, indentacao + 1)
        )

    return "\n".join(resultado)
