import re


class Token:
    def __init__(self, token_type, value, line, column):
        self.type = token_type
        self.value = value
        self.line = line
        self.column = column

    def __repr__(self):
        return (
            f"Token({self.type}, {self.value!r}, "
            f"Line={self.line}, Column={self.column})"
        )


class LexicalError:
    def __init__(self, message, line, column):
        self.message = message
        self.line = line
        self.column = column

    def __str__(self):
        return (
            f"Lexical error at line {self.line}, "
            f"column {self.column}: {self.message}"
        )

    __repr__ = __str__


class Lexer:
    KEYWORDS = {
        "START", "END",
        "INT", "FLOAT", "STRING", "BOOL",
        "READ", "WRITE",
        "IF", "ELSE", "WHILE",
        "TRUE", "FALSE",
        "AND", "OR", "NOT"
    }

    ESCAPES = {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}

    # L'ordre compte : FLOAT avant INTEGER, cas d'erreur avant le cas général
    TOKEN_RE = re.compile(
        r"(?P<SPACES>[^\S\n]+)"
        r"|(?P<NL>\n)"
        r"|(?P<FLOAT>[0-9]+\.[0-9]+)"
        r"|(?P<BAD_NUMBER>[0-9]+\.)"
        r"|(?P<INTEGER>[0-9]+)"
        r"|(?P<IDENTIFIER>[A-Za-z_][A-Za-z0-9_]*)"
        r'|(?P<STRING_LITERAL>"(?:[^"\\\n]|\\.)*")'
        r'|(?P<BAD_STRING>"[^\n]*)'
        r"|(?P<OPERATOR>==|!=|<=|>=|[+\-*/=<>])"
        r"|(?P<SEPARATOR>[;(){},])"
    )

    def __init__(self, source_code):
        self.source = source_code
        self.tokens = []
        self.errors = []

    def add_token(self, token_type, value, line, column):
        self.tokens.append(Token(token_type, value, line, column))

    def add_error(self, message, line, column):
        self.errors.append(LexicalError(message, line, column))

    def decode_string(self, raw):
        return re.sub(
            r"\\(.)",
            lambda m: self.ESCAPES.get(m.group(1), m.group(1)),
            raw,
        )

    def tokenize(self):
        position, line, column = 0, 1, 1

        while position < len(self.source):
            match = self.TOKEN_RE.match(self.source, position)

            if match is None:
                # caractère illégal : on signale, on avance d'un caractère
                lexeme = self.source[position]
                category = None
                self.add_error(f"invalid character {lexeme!r}", line, column)
            else:
                category = match.lastgroup
                lexeme = match.group()

            start_line, start_column = line, column

            if category == "IDENTIFIER":
                token_type = "KEYWORD" if lexeme in self.KEYWORDS else "IDENTIFIER"
                self.add_token(token_type, lexeme, start_line, start_column)

            elif category == "STRING_LITERAL":
                self.add_token(
                    "STRING_LITERAL",
                    self.decode_string(lexeme[1:-1]),
                    start_line, start_column
                )

            elif category == "BAD_NUMBER":
                self.add_error(
                    "invalid number", start_line, start_column + len(lexeme)
                )

            elif category == "BAD_STRING":
                self.add_error("unterminated string", start_line, start_column)

            elif category in {"FLOAT", "INTEGER", "OPERATOR", "SEPARATOR"}:
                self.add_token(category, lexeme, start_line, start_column)

            # SPACES / NL : ignorés (mais la position avance)

            for char in lexeme:
                if char == "\n":
                    line += 1
                    column = 1
                else:
                    column += 1

            position += len(lexeme)

        return self.tokens, self.errors
