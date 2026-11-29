import ply.yacc as yacc
import lexico

tokens = lexico.tokens
#estrutura para o programa completo
def p_programa(p):
    'programa : INICIO comandos FIM'
    p[0] = p[2]

#estrutura para comandos
def p_comandos_um(p):
    'comandos : comando'
    p[0] = [p[1]]

def p_comandos_varios(p):
    'comandos : comandos comando'
    p[0] = p[1] + [p[2]]

#comando que podemos ter

def p_comando_var(p):
    'comando : VAR ID ATRIBUICAO expr'
    p[0] = ('VAR', p[2], p[4])

def p_comando_imprimir(p):
    'comando : IMPRIMIR expr'
    p[0] = ('IMPRIMIR', p[2])

def p_comando_servico(p):
    'comando : chamada_servico'
    p[0] = p[1]

def p_chamada_servico(p):
    'chamada_servico : SERVICO ID ABRE_PARENTESES argumentos_opcionais FECHA_PARENTESES saida_opcional'
    p[0] = ('SERVICO', p[2], p[4], p[6])


# Argumentos opcionais: podem existir ou não

def p_argumentos_opcionais_vazio(p):
    'argumentos_opcionais :'
    p[0] = []


def p_argumentos_opcionais_valor(p):
    'argumentos_opcionais : argumentos'
    p[0] = p[1]


# Variável de saída opcional: -> ID

def p_saida_opcional_vazia(p):
    'saida_opcional :'
    p[0] = None


def p_saida_opcional_valor(p):
    'saida_opcional : SETA ID'
    p[0] = p[2]


# Argumentos separados por vírgula

def p_argumentos_um(p):
    'argumentos : expr'
    p[0] = [p[1]]


def p_argumentos_varios(p):
    'argumentos : argumentos VIRGULA expr'
    p[0] = p[1] + [p[3]]

EXPRESSOES

def p_expr(p):
    'expr : comparacao'
    p[0] = p[1]


# Comparações: somente uma comparação por expressão

def p_comparacao_simples(p):
    'comparacao : soma'
    p[0] = p[1]


def p_comparacao_operacao(p):
    'comparacao : soma operador_comparacao soma'
    p[0] = ('COMPARACAO', p[2], p[1], p[3])


def p_operador_comparacao(p):
    '''operador_comparacao : IGUAL_IGUAL
                           | DIFERENTE
                           | MENOR
                           | MENOR_IGUAL
                           | MAIOR
                           | MAIOR_IGUAL'''
    p[0] = p[1]


# Soma e subtração

def p_soma_termo(p):
    'soma : termo'
    p[0] = p[1]


def p_soma_mais(p):
    'soma : soma MAIS termo'
    p[0] = ('OPERACAO', '+', p[1], p[3])


def p_soma_menos(p):
    'soma : soma MENOS termo'
    p[0] = ('OPERACAO', '-', p[1], p[3])


# Multiplicação e divisão

def p_termo_unario(p):
    'termo : unario'
    p[0] = p[1]


def p_termo_multiplicacao(p):
    'termo : termo MULTIPLICACAO unario'
    p[0] = ('OPERACAO', '*', p[1], p[3])


def p_termo_divisao(p):
    'termo : termo DIVISAO unario'
    p[0] = ('OPERACAO', '/', p[1], p[3])


# Menos unário

def p_unario_menos(p):
    'unario : MENOS unario'
    p[0] = ('NEGATIVO', p[2])


def p_unario_atomo(p):
    'unario : atomo'
    p[0] = p[1]


# Valores, identificadores e parênteses

def p_atomo_id(p):
    'atomo : ID'
    p[0] = ('ID', p[1])


def p_atomo_num(p):
    'atomo : NUM'
    p[0] = ('NUM', p[1])


def p_atomo_str(p):
    'atomo : STR'
    p[0] = ('STR', p[1])


def p_atomo_verdadeiro(p):
    'atomo : VERDADEIRO'
    p[0] = ('BOOLEANO', True)


def p_atomo_falso(p):
    'atomo : FALSO'
    p[0] = ('BOOLEANO', False)


def p_atomo_parenteses(p):
    'atomo : ABRE_PARENTESES expr FECHA_PARENTESES'
    p[0] = p[2]

#CONDICIONAIS

# SENAO opcional: condição sem alternativa

def p_comando_se(p):
    'comando : SE expr ENTAO comandos FIM'
    p[0] = ('SE', p[2], p[4], None)


# Condição com SENAO

def p_comando_se_senao(p):
    'comando : SE expr ENTAO comandos SENAO comandos FIM'
    p[0] = ('SE', p[2], p[4], p[6])


def p_comando_repita(p):
    'comando : REPITA expr VEZES comandos FIM'
    p[0] = ('REPITA', p[2], p[4])

def p_error(p):
    if p:
        print(
            f"Erro sintático na linha {p.lineno}: "
            f"token inesperado {p.type} ({p.value})"
        )
    else:
        print("Erro sintático: fim inesperado do programa")

parser = yacc.yacc()

codigo = """
INICIO
    VAR idade = 20
    VAR total = 2 + 3 * 4

    SE idade >= 18 ENTAO
        IMPRIMIR "Maior de idade"
    SENAO
        IMPRIMIR "Menor de idade"
    FIM

    REPITA 3 VEZES
        IMPRIMIR total
    FIM
FIM
"""

resultado = parser.parse(codigo, lexer=lexico.lexer)

print(resultado)