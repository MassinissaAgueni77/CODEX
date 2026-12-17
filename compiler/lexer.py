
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


class Lexer:
    KEYWORDS = {
        "START", "END",
        "INT", "FLOAT", "STRING", "BOOL",
        "READ", "WRITE",
        "IF", "ELSE", "WHILE",
        "TRUE", "FALSE",
        "AND", "OR", "NOT"
    }

    TWO_CHAR_OPERATORS = {"==", "!=", ">=", "<="}
    ONE_CHAR_OPERATORS = {"+", "-", "*", "/", "=", ">", "<"}
    SEPARATORS = {";", "(", ")", "{", "}", ","}

    def __init__(self, source_code):
        self.source = source_code
        self.position = 0
        self.line = 1
        self.column = 1
        self.tokens = []
        self.errors = []

    def current_char(self):
        if self.position >= len(self.source):
            return None
        return self.source[self.position]

    def advance(self):
        char = self.current_char()

        if char is not None:
            self.position += 1

            if char == "\n":
                self.line += 1
                self.column = 1
            else:
                self.column += 1

        return char

    def add_token(self, token_type, value, line, column):
        self.tokens.append(Token(token_type, value, line, column))

    def read_identifier(self):
        start_line = self.line
        start_column = self.column
        value = ""

        while self.current_char() is not None:
            char = self.current_char()

            if char.isalnum() or char == "_":
                value += self.advance()
            else:
                break

        if value in self.KEYWORDS:
            token_type = "KEYWORD"
        else:
            token_type = "IDENTIFIER"

        self.add_token(token_type, value, start_line, start_column)

    def read_number(self):
        start_line = self.line
        start_column = self.column
        value = ""

        while self.current_char() is not None:
            if self.current_char().isdigit():
                value += self.advance()
            else:
                break

        if self.current_char() == ".":
            value += self.advance()

            if self.current_char() is None or not self.current_char().isdigit():
                self.errors.append(
                    f"Lexical error at line {self.line}, "
                    f"column {self.column}: invalid number"
                )
                return

            while self.current_char() is not None:
                if self.current_char().isdigit():
                    value += self.advance()
                else:
                    break

            self.add_token("FLOAT", value, start_line, start_column)
        else:
            self.add_token("INTEGER", value, start_line, start_column)

    def read_string(self):
        start_line = self.line
        start_column = self.column

        self.advance()
        value = ""

        while self.current_char() is not None:
            char = self.current_char()

            if char == '"':
                self.advance()
                self.add_token(
                    "STRING_LITERAL", value, start_line, start_column
                )
                return

            if char == "\n":
                self.errors.append(
                    f"Lexical error at line {start_line}, "
                    f"column {start_column}: unterminated string"
                )
                return

            if char == "\\":
                self.advance()
                next_char = self.current_char()

                if next_char is None:
                    break

                escapes = {
                    "n": "\n",
                    "t": "\t",
                    '"': '"',
                    "\\": "\\"
                }

                value += escapes.get(next_char, next_char)
                self.advance()
            else:
                value += self.advance()

        self.errors.append(
            f"Lexical error at line {start_line}, "
            f"column {start_column}: unterminated string"
        )

    def tokenize(self):
        while self.current_char() is not None:
            char = self.current_char()

            if char.isspace():
                self.advance()
                continue

            start_line = self.line
            start_column = self.column

            if char.isalpha() or char == "_":
                self.read_identifier()

            elif char.isdigit():
                self.read_number()

            elif char == '"':
                self.read_string()

            elif self.source[
                self.position:self.position + 2
            ] in self.TWO_CHAR_OPERATORS:
                operator = self.advance() + self.advance()
                self.add_token(
                    "OPERATOR", operator, start_line, start_column
                )

            elif char in self.ONE_CHAR_OPERATORS:
                self.advance()
                self.add_token(
                    "OPERATOR", char, start_line, start_column
                )

            elif char in self.SEPARATORS:
                self.advance()
                self.add_token(
                    "SEPARATOR", char, start_line, start_column
                )

            else:
                self.errors.append(
                    f"Lexical error at line {self.line}, "
                    f"column {self.column}: invalid character {char!r}"
                )
                self.advance()

        return self.tokens, self.errors
