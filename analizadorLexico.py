import re

# Palavras reservadas da linguagem Mini_Pascal
PALAVRAS_RESERVADAS = {
    "absolute", "array", "begin", "case", "char", "const", "div", "do",
    "dowto", "else", "end", "external", "file", "for", "forward", "func", "function",
    "goto", "if", "implementation", "integer", "interface", "interrupt", "label", "main",
    "nil", "nit", "of", "packed", "proc", "program", "real", "record", "repeat",
    "set", "shl", "shr", "string", "then", "to", "type", "unit",
    "until", "uses", "var", "while", "with", "xor"
}

# Tokens fixos
TOKENS = {
    ":=": "ATRIBUICAO",
    "+": "OP_ARITMETICO",
    "-": "OP_ARITMETICO",
    "*": "OP_ARITMETICO",
    "/": "OP_ARITMETICO",
    "mod": "OP_ARITMETICO",
    "=": "OP_RELACIONAL",
    ">=": "OP_RELACIONAL",
    "<=": "OP_RELACIONAL",
    ">": "OP_RELACIONAL",
    "<": "OP_RELACIONAL",
    "<>": "OP_RELACIONAL",
    "and": "OP_LOGICO",
    "or": "OP_LOGICO",
    "not": "OP_LOGICO",
    ",": "SIMBOLO_ESPECIAL",
    ":": "SIMBOLO_ESPECIAL",
    ";": "SIMBOLO_ESPECIAL",
    ".": "FIM",
    "(": "SIMBOLO_ESPECIAL",
    ")": "SIMBOLO_ESPECIAL",
}

# Expressões regulares para diferentes tokens
regex_int = re.compile(r'^\d+$')
regex_real = re.compile(r'^\d+\.\d+([eE][+-]?\d+)?$')
regex_identificador = re.compile(r'^[a-zA-Z_][a-zA-Z0-9_]*$')
regex_char_const = re.compile(r"^'.'$")
regex_string_const = re.compile(r'^".*"$')

def remove_comentarios(codigo):
    # Remove comentários /* ... */
    return re.sub(r'/\*.*?\*/', '', codigo, flags=re.DOTALL)

def next_token(codigo, pos):
    # Pula espaços, tabs, quebras de linha
    while pos < len(codigo) and codigo[pos] in ' \t\r\n':
        pos += 1
    if pos >= len(codigo):
        return None, None, pos

    # Verificar comentários
    if codigo.startswith("/*", pos):
        fim = codigo.find("*/", pos+2)
        if fim == -1:
            raise ValueError("Comentário não fechado")
        return None, None, fim + 2

    # Verificar operadores e símbolos especiais (prioridade para dois caracteres)
    for op in sorted(TOKENS.keys(), key=lambda x: -len(x)):
        if codigo.startswith(op, pos):
            return op, TOKENS[op], pos + len(op)

    # Verificar números, identificadores, constantes etc.
    i = pos
    if codigo[i].isalpha() or codigo[i] == '_':  # palavra ou identificador ou palavra reservada
        while i < len(codigo) and (codigo[i].isalnum() or codigo[i] == '_'):
            i += 1
        cadeia = codigo[pos:i].lower()
        if cadeia in PALAVRAS_RESERVADAS:
            return cadeia, "PALAVRA_RESERVADA", i
        elif cadeia in {"and", "or", "not", "mod"}:
            return cadeia, TOKENS[cadeia], i
        else:
            return cadeia, "IDENTIFICADOR", i

    elif codigo[i].isdigit():  # número inteiro ou real
        while i < len(codigo) and codigo[i].isdigit():
            i += 1
        if i < len(codigo) and codigo[i] == '.':
            i += 1
            if i < len(codigo) and codigo[i].isdigit():
                while i < len(codigo) and codigo[i].isdigit():
                    i += 1
                # Checar expoente opcional
                if i < len(codigo) and codigo[i] in 'eE':
                    i += 1
                    if i < len(codigo) and codigo[i] in '+-':
                        i += 1
                    if i < len(codigo) and codigo[i].isdigit():
                        while i < len(codigo) and codigo[i].isdigit():
                            i += 1
                    else:
                        raise ValueError("Número real com expoente inválido")
                cadeia = codigo[pos:i]
                return cadeia, "NUM_REAL", i
            else:
                # Foi só um ponto, pode ser fim de sentença
                cadeia = codigo[pos:i-1]
                return cadeia, "NUM_INTEIRO", i-1
        else:
            cadeia = codigo[pos:i]
            return cadeia, "NUM_INTEIRO", i

    elif codigo[i] == "'":  # Constante char
        if i+2 < len(codigo) and codigo[i+2] == "'":
            cadeia = codigo[i:i+3]
            return cadeia, "CONST_CHAR", i+3
        else:
            raise ValueError("Constante char inválida")

    elif codigo[i] == '"':  # Constante string
        j = i + 1
        while j < len(codigo) and codigo[j] != '"':
            j += 1
        if j >= len(codigo):
            raise ValueError("Constante string não fechada")
        cadeia = codigo[i:j+1]
        return cadeia, "CONST_STRING", j+1

    else:
        # Símbolo desconhecido
        return codigo[i], "DESCONHECIDO", i+1


def analyze_code(codigo):
    codigo = remove_comentarios(codigo)
    pos = 0
    resultado = []

    while True:
        try:
            lexema, token, pos = next_token(codigo, pos)
        except ValueError as ve:
            resultado.append((str(ve), "ERRO"))
            break
        if lexema is None and token is None:
            break
        if token != None:
            resultado.append((lexema, token))
    return resultado


if __name__ == "__main__":
    print("Iniciando análise...")

    try:
        with open("codigo.txt", "r", encoding="utf-8") as entrada:
            codigo = entrada.read()
        print("Arquivo lido com sucesso!")

        resultado = analyze_code(codigo)

        with open("saida.txt", "w", encoding="utf-8") as saida:
            for lexema, token in resultado:
                saida.write(f"<{lexema}, {token}>\n")

        print("Análise concluída. Resultados salvos em 'saida.txt'.")
    except FileNotFoundError:
        print("Arquivo 'codigo.txt' não encontrado.")
    except Exception as e:
        print(f"Erro inesperado: {e}")
