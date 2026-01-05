import ply.lex as lex

# Daftar nama token
tokens = (
    'ID', 'NUM', 'ASSIGN', 'PRINT',
    'PLUS', 'MINUS', 'TIMES', 'DIVIDE',
    'LPAREN', 'RPAREN', 'SEMI', 'COMMA'
)

# Regex untuk token sederhana
t_ASSIGN = r':='
t_PLUS   = r'\+'
t_MINUS  = r'-'
t_TIMES  = r'\*'
t_DIVIDE = r'/'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_SEMI   = r';'
t_COMMA  = r','

# Token dengan logika (Keyword & Identifier)
def t_PRINT(t):
    r'print'
    return t

def t_ID(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    return t

def t_NUM(t):
    r'\d+'
    t.value = int(t.value)
    return t

# Abaikan spasi dan tab
t_ignore = ' \t'

# Pantau nomor baris
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# Penanganan error leksikal
def t_error(t):
    print(f"Karakter ilegal '{t.value[0]}' di baris {t.lineno}")
    t.lexer.skip(1)

lexer = lex.lex()