import ply.yacc as yacc
from lexer_ply import tokens

# Symbol Table (Memori)
symbol_table = {}

# Definisi Prioritas (Menangani ambiguitas secara otomatis)
precedence = (
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES', 'DIVIDE'),
)

# --- Aturan Tata Bahasa (Grammar) ---

def p_program(p):
    '''program : statements'''
    p[0] = p[1]

def p_statements_multiple(p):
    '''statements : statements SEMI statement
                  | statement'''
    pass

def p_statement_assign(p):
    '''statement : ID ASSIGN expression'''
    symbol_table[p[1]] = p[3]
    print(f"   [SEMANTIC] Assign: {p[1]} = {p[3]}")

def p_statement_print(p):
    '''statement : PRINT LPAREN expression_list RPAREN'''
    print(f"   [OUTPUT] {p[3]}")

# Aturan Unik 1LP: ( Stm , Exp )
def p_expression_nested(p):
    '''expression : LPAREN statement COMMA expression RPAREN'''
    p[0] = p[4]

def p_expression_binop(p):
    '''expression : expression PLUS expression
                  | expression MINUS expression
                  | expression TIMES expression
                  | expression DIVIDE expression'''
    if p[2] == '+': p[0] = p[1] + p[3]
    elif p[2] == '-': p[0] = p[1] - p[3]
    elif p[2] == '*': p[0] = p[1] * p[3]
    elif p[2] == '/': 
        if p[3] == 0: raise ZeroDivisionError("Pembagian nol!")
        p[0] = p[1] / p[3]

def p_expression_group(p):
    'expression : LPAREN expression RPAREN'
    p[0] = p[2]

def p_expression_number(p):
    'expression : NUM'
    p[0] = p[1]

def p_expression_id(p):
    'expression : ID'
    try:
        p[0] = symbol_table[p[1]]
    except KeyError:
        print(f"Error Semantik: Variabel '{p[1]}' belum didefinisikan.")
        p[0] = 0

def p_expression_list(p):
    '''expression_list : expression_list COMMA expression
                       | expression'''
    if len(p) == 4:
        p[0] = p[1] + [p[3]]
    else:
        p[0] = [p[1]]

def p_error(p):
    if p:
        print(f"Syntax Error pada token '{p.value}' baris {p.lineno}")
    else:
        print("Syntax Error: Input tidak lengkap")

parser = yacc.yacc()