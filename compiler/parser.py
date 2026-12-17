
class ParserError(Exception):
    pass


class Parser:

    TYPES = {"INT", "FLOAT", "STRING", "BOOL"}

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0
        self.errors = []

    def current(self):
        if self.position >= len(self.tokens):
            return None
        return self.tokens[self.position]

    def advance(self):
        token = self.current()
        if token is not None:
            self.position += 1
        return token

    def check(self, value):
        token = self.current()
        return token is not None and token.value == value

    def expect(self, value):
        if self.check(value):
            return self.advance()

        token = self.current()

        if token:
            raise ParserError(
                f"Expected '{value}' at line {token.line}, "
                f"column {token.column}, got '{token.value}'"
            )

        raise ParserError(
            f"Expected '{value}' but reached end of program"
        )

    def expect_type(self, token_type):
        token = self.current()

        if token is not None and token.type == token_type:
            return self.advance()

        if token:
            raise ParserError(
                f"Expected {token_type} at line {token.line}, "
                f"column {token.column}"
            )

        raise ParserError(
            f"Expected {token_type}, got end of program"
        )

    def synchronize(self):
        """
        Skip the remaining tokens of an invalid statement.
        Stop at a semicolon, closing brace, END, or a new statement.
        """
        statement_keywords = (
            self.TYPES | {"READ", "WRITE", "IF", "WHILE"}
        )

        while self.current() is not None:

            if self.check(";"):
                self.advance()
                return

            if self.check("}") or self.check("END"):
                return

            token = self.current()

            if (
                token.value in statement_keywords
                or token.type == "IDENTIFIER"
            ):
                return

            self.advance()

    def parse(self):
        self.expect("START")

        while self.current() is not None and not self.check("END"):
            old_position = self.position

            try:
                self.statement()

            except ParserError as error:
                self.errors.append(str(error))
                self.synchronize()

            if self.position == old_position:
                self.advance()

        self.expect("END")

        if self.current() is not None:
            token = self.current()
            raise ParserError(
                f"Unexpected '{token.value}' after END "
                f"at line {token.line}, column {token.column}"
            )

        return len(self.errors) == 0

    def statement(self):
        token = self.current()

        if token is None:
            raise ParserError("Unexpected end of program")

        if token.value in self.TYPES:
            self.declaration()

        elif token.value == "WRITE":
            self.write_statement()

        elif token.value == "READ":
            self.read_statement()

        elif token.value == "IF":
            self.if_statement()

        elif token.value == "WHILE":
            self.while_statement()

        elif token.type == "IDENTIFIER":
            self.assignment()

        else:
            raise ParserError(
                f"Invalid statement '{token.value}' "
                f"at line {token.line}, column {token.column}"
            )

    def declaration(self):
        self.advance()
        self.expect_type("IDENTIFIER")

        if self.check("="):
            self.advance()
            self.expression()

        self.expect(";")

    def assignment(self):
        self.expect_type("IDENTIFIER")
        self.expect("=")
        self.expression()
        self.expect(";")

    def write_statement(self):
        self.expect("WRITE")
        self.expect("(")
        self.expression()
        self.expect(")")
        self.expect(";")

    def read_statement(self):
        self.expect("READ")
        self.expect("(")
        self.expect_type("IDENTIFIER")
        self.expect(")")
        self.expect(";")

    def if_statement(self):
        self.expect("IF")
        self.expect("(")
        self.expression()
        self.expect(")")
        self.block()

        if self.check("ELSE"):
            self.advance()
            self.block()

    def while_statement(self):
        self.expect("WHILE")
        self.expect("(")
        self.expression()
        self.expect(")")
        self.block()

    def block(self):
        self.expect("{")

        while self.current() is not None and not self.check("}"):
            old_position = self.position

            try:
                self.statement()

            except ParserError as error:
                self.errors.append(str(error))
                self.synchronize()

            if self.position == old_position:
                self.advance()

        self.expect("}")

    # Expression precedence:
    # OR -> AND -> NOT -> comparison
    # -> addition -> multiplication -> primary

    def expression(self):
        self.logical_or()

    def logical_or(self):
        self.logical_and()

        while self.check("OR"):
            self.advance()
            self.logical_and()

    def logical_and(self):
        self.logical_not()

        while self.check("AND"):
            self.advance()
            self.logical_not()

    def logical_not(self):
        if self.check("NOT"):
            self.advance()
            self.logical_not()
        else:
            self.comparison()

    def comparison(self):
        self.addition()

        operators = {"==", "!=", ">", "<", ">=", "<="}

        while (
            self.current() is not None
            and self.current().value in operators
        ):
            self.advance()
            self.addition()

    def addition(self):
        self.multiplication()

        while (
            self.current() is not None
            and self.current().value in {"+", "-"}
        ):
            self.advance()
            self.multiplication()

    def multiplication(self):
        self.unary()

        while (
            self.current() is not None
            and self.current().value in {"*", "/"}
        ):
            self.advance()
            self.unary()

    def unary(self):
        if (
            self.current() is not None
            and self.current().value in {"+", "-"}
        ):
            self.advance()
            self.unary()
        else:
            self.primary()

    def primary(self):
        token = self.current()

        if token is None:
            raise ParserError(
                "Expected expression, got end of program"
            )

        if token.type in {
            "INTEGER", "FLOAT", "STRING_LITERAL", "IDENTIFIER"
        } or token.value in {"TRUE", "FALSE"}:
            self.advance()

        elif token.value == "(":
            self.advance()
            self.expression()
            self.expect(")")

        else:
            raise ParserError(
                f"Invalid expression at line {token.line}, "
                f"column {token.column}: '{token.value}'"
            )
