class SemanticError(Exception):
    pass


class SemanticAnalyzer:

    TYPES = {"INT", "FLOAT", "STRING", "BOOL"}

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0
        self.symbols = {}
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

    def error(self, message, token=None):
        """Lève une erreur (l'analyse de l'instruction est interrompue)."""
        token = token or self.current()

        if token:
            raise SemanticError(
                f"{message} at line {token.line}, column {token.column}"
            )

        raise SemanticError(message)

    def report(self, message, token=None):
        """Enregistre une erreur sans interrompre l'analyse."""
        token = token or self.current()

        if token:
            self.errors.append(
                f"{message} at line {token.line}, column {token.column}"
            )
        else:
            self.errors.append(message)

    def expect(self, value):
        if self.check(value):
            return self.advance()

        self.error(f"Expected '{value}'")

    def compatible(self, expected, actual):
        return (
            expected == actual
            or (expected == "FLOAT" and actual == "INT")
        )

    def synchronize(self):
        while self.current() is not None:
            if self.check(";"):
                self.advance()
                return

            if self.check("}"):
                return

            self.advance()

    def analyze(self):
        self.expect("START")

        while self.current() is not None and not self.check("END"):
            old_position = self.position

            try:
                self.statement()

            except SemanticError as error:
                self.errors.append(str(error))
                self.synchronize()

            if self.position == old_position:
                self.advance()

        self.expect("END")

        return len(self.errors) == 0

    def statement(self):
        token = self.current()

        if token is None:
            return

        if token.value in self.TYPES:
            self.declaration()

        elif token.type == "IDENTIFIER":
            self.assignment()

        elif token.value == "WRITE":
            self.write_statement()

        elif token.value == "READ":
            self.read_statement()

        elif token.value in {"IF", "WHILE"}:
            self.condition()

        else:
            self.error(f"Invalid statement '{token.value}'", token)

    def declaration(self):
        variable_type = self.advance().value
        name_token = self.expect_identifier()
        name = name_token.value

        if name in self.symbols:
            self.error(f"Variable '{name}' already declared", name_token)

        self.symbols[name] = variable_type

        if self.check("="):
            self.advance()
            actual_type = self.expression()

            if not self.compatible(variable_type, actual_type):
                self.error(
                    f"Type mismatch: variable '{name}' is "
                    f"{variable_type}, but value is {actual_type}",
                    name_token
                )

        self.expect(";")

    def expect_identifier(self):
        token = self.current()

        if token is not None and token.type == "IDENTIFIER":
            return self.advance()

        self.error("Expected an identifier", token)

    def assignment(self):
        name_token = self.advance()
        name = name_token.value

        if name not in self.symbols:
            self.error(f"Undeclared variable '{name}'", name_token)

        self.expect("=")
        actual_type = self.expression()

        if not self.compatible(self.symbols[name], actual_type):
            self.error(
                f"Type mismatch: variable '{name}' is "
                f"{self.symbols[name]}, but value is {actual_type}",
                name_token
            )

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

        token = self.expect_identifier()

        if token.value not in self.symbols:
            self.error(
                f"Undeclared variable '{token.value}'", token
            )

        self.expect(")")
        self.expect(";")

    def condition(self):
        self.advance()
        self.expect("(")

        start_token = self.current()
        result = self.expression()

        # report() et non error() : on continue pour analyser le bloc
        if result != "BOOL":
            self.report("Condition must be BOOLEAN", start_token)

        self.expect(")")
        self.block()

        if self.check("ELSE"):
            self.advance()
            self.block()

    def block(self):
        self.expect("{")

        while self.current() is not None and not self.check("}"):
            old_position = self.position

            try:
                self.statement()
            except SemanticError as error:
                self.errors.append(str(error))
                self.synchronize()

            if self.position == old_position:
                self.advance()

        self.expect("}")

    # ---------- Expression analysis ----------

    def expression(self):
        return self.logical_or()

    def logical_or(self):
        result = self.logical_and()

        while self.check("OR"):
            self.advance()
            right = self.logical_and()

            if result != "BOOL" or right != "BOOL":
                self.error("OR requires BOOLEAN operands")

            result = "BOOL"

        return result

    def logical_and(self):
        result = self.comparison()

        while self.check("AND"):
            self.advance()
            right = self.comparison()

            if result != "BOOL" or right != "BOOL":
                self.error("AND requires BOOLEAN operands")

            result = "BOOL"

        return result

    def comparison(self):
        result = self.addition()

        operators = {"==", "!=", ">", "<", ">=", "<="}

        while self.current() is not None and self.current().value in operators:
            operator = self.advance().value
            right = self.addition()

            numeric = {"INT", "FLOAT"}

            if operator in {">", "<", ">=", "<="}:
                if result not in numeric or right not in numeric:
                    self.error("Comparison requires numeric operands")

            elif not (
                result == right
                or (result in numeric and right in numeric)
            ):
                self.error("Incompatible comparison operands")

            result = "BOOL"

        return result

    def addition(self):
        result = self.multiplication()

        while self.current() is not None and self.current().value in {"+", "-"}:
            operator = self.advance().value
            right = self.multiplication()

            if operator == "+" and result == "STRING" and right == "STRING":
                result = "STRING"

            elif result in {"INT", "FLOAT"} and right in {"INT", "FLOAT"}:
                result = (
                    "FLOAT" if "FLOAT" in {result, right} else "INT"
                )

            else:
                self.error(f"Invalid operation '{operator}'")

        return result

    def multiplication(self):
        result = self.unary()

        while self.current() is not None and self.current().value in {"*", "/"}:
            operator = self.advance().value
            right = self.unary()

            if result not in {"INT", "FLOAT"} or right not in {"INT", "FLOAT"}:
                self.error(f"Invalid operation '{operator}'")

            if operator == "/" or "FLOAT" in {result, right}:
                result = "FLOAT"
            else:
                result = "INT"

        return result

    def unary(self):
        if self.check("NOT"):
            self.advance()
            result = self.unary()

            if result != "BOOL":
                self.error("NOT requires a BOOLEAN operand")

            return "BOOL"

        if self.check("-") or self.check("+"):
            self.advance()
            result = self.unary()

            if result not in {"INT", "FLOAT"}:
                self.error("Unary operator requires numeric operand")

            return result

        return self.primary()

    def primary(self):
        token = self.current()

        if token is None:
            self.error("Expected an expression")

        if token.value == "(":
            self.advance()
            result = self.expression()
            self.expect(")")
            return result

        if token.type == "INTEGER":
            self.advance()
            return "INT"

        if token.type == "FLOAT":
            self.advance()
            return "FLOAT"

        if token.type == "STRING_LITERAL":
            self.advance()
            return "STRING"

        if token.value in {"TRUE", "FALSE"}:
            self.advance()
            return "BOOL"

        if token.type == "IDENTIFIER":
            self.advance()

            if token.value not in self.symbols:
                self.error(
                    f"Undeclared variable '{token.value}'", token
                )

            return self.symbols[token.value]

        self.error(f"Invalid expression '{token.value}'", token)
