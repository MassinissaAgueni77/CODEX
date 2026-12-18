import re

MOTS_CLES = {
    "START", "END",
    "INT", "FLOAT", "STRING", "BOOL",
    "READ", "WRITE",
    "IF", "ELSE", "WHILE",
    "TRUE", "FALSE",
    "AND", "OR", "NOT",
}

TOKEN_RE = re.compile(
    r"(?P<SPACES>[ \t\r]+)"
    r"|(?P<COMMENT>//[^\n]*)"
    r"|(?P<NEWLINE>\n)"
    r'|(?P<STRING>"(?:\\.|[^"\\\n])*")'
    r'|(?P<OPEN_STRING>"[^\n]*)'
    r"|(?P<INVALID>[0-9]+(?:\.[0-9]+)?[A-Za-z_][A-Za-z0-9_]*|[0-9]+\.(?![0-9]))"
    r"|(?P<FLOAT>[0-9]+\.[0-9]+)"
    r"|(?P<INT>[0-9]+)"
    r"|(?P<IDENT>[A-Za-z_][A-Za-z0-9_]*)"
    r"|(?P<OPERATOR>==|!=|<=|>=|[+\-*/%=<>])"
    r"|(?P<SEPARATOR>[(){};:,])"
)


def echappement_invalide(lexeme):
    """True si la chaîne contient un \\x autre que \\n \\t \\" \\\\."""
    nettoye = lexeme.replace("\\\\", "  ")
    return re.search(r'\\[^nt"]', nettoye) is not None


def analyser_lexicalement(source):
    """Retourne (tokens, erreurs)."""
    tokens = []
    erreurs = []
    position = 0
    ligne = 1
    colonne = 1

    def erreur(message):
        erreurs.append({"message": message, "ligne": ligne, "colonne": colonne})

    while position < len(source):
        match = TOKEN_RE.match(source, position)

        if match is None:
            erreur(f"Caractère illégal {source[position]!r}")
            position += 1
            colonne += 1
            continue

        categorie = match.lastgroup
        lexeme = match.group()

        if categorie == "NEWLINE":
            ligne += 1
            colonne = 1
            position = match.end()
            continue

        if categorie == "OPEN_STRING":
            erreur("Chaîne non fermée")
        elif categorie == "INVALID":
            erreur(f"Nombre ou identificateur invalide {lexeme!r}")
        elif categorie not in {"SPACES", "COMMENT"}:
            if categorie == "IDENT" and lexeme in MOTS_CLES:
                categorie = "KEYWORD"
            if categorie == "STRING" and echappement_invalide(lexeme):
                erreur(f"Séquence d'échappement invalide dans {lexeme}")
            else:
                tokens.append({
                    "type": categorie,
                    "lexeme": lexeme,
                    "ligne": ligne,
                    "colonne": colonne,
                })

        colonne += len(lexeme)
        position = match.end()

    tokens.append({"type": "EOF", "lexeme": "$", "ligne": ligne, "colonne": colonne})
    return tokens, erreurs


if __name__ == "__main__":
    programme = """START
INT n = 12abc;
STRING s = "hello;
STRING t = "a\\tb\\q";
FLOAT x = 3.;   // un commentaire
WRITE("ok\\n");
IF (n >= 10 AND NOT FALSE) { n = n + 1; }
y = x @ 2;
END
"""
    tokens, erreurs = analyser_lexicalement(programme)

    for t in tokens:
        print(f"{t['ligne']:>2}:{t['colonne']:<3} {t['type']:<11} {t['lexeme']}")

    print("\n--- Erreurs lexicales ---")
    for e in erreurs:
        print(f"Ligne {e['ligne']}, colonne {e['colonne']} : {e['message']}")
    if not erreurs:
        print("Aucune erreur lexicale.")
