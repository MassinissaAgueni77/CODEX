
from compiler.lexer import Lexer
from compiler.parser import Parser, ParserError
from compiler.semantic import SemanticAnalyzer, SemanticError

code = """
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

print("\n========== CODEX COMPILER ==========\n")

lexer = Lexer(code)
tokens, lexical_errors = lexer.tokenize()

if lexical_errors:
    print("LEXICAL ANALYSIS: FAILED")
    for error in lexical_errors:
        print(error)

else:
    print("LEXICAL ANALYSIS: SUCCESS")

    try:
        parser = Parser(tokens)
        parser.parse()
        print("SYNTAX ANALYSIS: SUCCESS")

        semantic = SemanticAnalyzer(tokens)
        semantic.analyze()

        if semantic.errors:
            print("SEMANTIC ANALYSIS: FAILED")
            for error in semantic.errors:
                print(error)
        else:
            print("SEMANTIC ANALYSIS: SUCCESS")

        print("\nSYMBOL TABLE:")
        print(semantic.symbols)

    except (ParserError, SemanticError) as error:
        print("ANALYSIS ERROR:")
        print(error)

print("\n========== END ==========")
