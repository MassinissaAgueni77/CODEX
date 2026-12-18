import sys

from compiler.lexer import analyser_lexicalement
from compiler.parser import Parser, ParserError
from compiler.semantic import SemanticAnalyzer, SemanticError

DEFAULT_CODE = """
START

STRING name = "Massi";
INT age = 20@;



READ(age);
WRITE(name);
WRITE(age + 10);

IF (age >= 18 {
    WRITE("Adult");
} ELSE {
    WRITE("Minor");
}

WHILE (age > 0) {
    age = age - 1;
}

END
"""


def load_code():
    """Lit un fichier passé en argument, sinon utilise le code par défaut."""
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as file:
            return file.read()
    return DEFAULT_CODE


def main():
    code = load_code()

    print("\n========== CODEX COMPILER ==========\n")

    # 1. Lexical analysis
    tokens, lexical_errors = analyser_lexicalement(code)

    if lexical_errors:
        print("LEXICAL ANALYSIS: FAILED")
        for error in lexical_errors:
            print(
                f"Lexical error at line {error['ligne']}, "
                f"column {error['colonne']}: {error['message']}"
            )
        print("\n========== END ==========")
        return

    print("LEXICAL ANALYSIS: SUCCESS")

    # 2. Syntax analysis
    parser = Parser(tokens)

    try:
        parser.parse()
    except ParserError as error:
        parser.errors.append(str(error))

    if parser.errors:
        print("SYNTAX ANALYSIS: FAILED")
        for error in parser.errors:
            print(f"Syntax Error: {error}")
        print("\n========== END ==========")
        return

    print("SYNTAX ANALYSIS: SUCCESS")

    # 3. Semantic analysis
    semantic = SemanticAnalyzer(tokens)

    try:
        semantic.analyze()
    except SemanticError as error:
        semantic.errors.append(str(error))

    if semantic.errors:
        print("SEMANTIC ANALYSIS: FAILED")
        for error in semantic.errors:
            print(f"Semantic Error: {error}")
    else:
        print("SEMANTIC ANALYSIS: SUCCESS")

    print("\nSYMBOL TABLE:")
    print(semantic.symbols)

    print("\n========== END ==========")


if __name__ == "__main__":
    main()
