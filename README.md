<h1 align="center">CODEX</h1>

<p align="center">
  <strong>A mini programming language and compiler</strong><br>
  Lexical Analysis • Syntax Analysis • Semantic Analysis
</p>

> Academic project – Compilation module (L3) – <UniversityOF BOUIRA> – 2027

---

## 1. Overview

CODEX is a simple programming language with a mini compiler that analyzes programs written in it. The compiler performs three analysis phases:

1. **Lexical analysis:** splits the source code into tokens and detects invalid characters.
2. **Syntax analysis:** checks that the program follows the CODEX grammar.
3. **Semantic analysis:** checks declarations, types and the validity of operations.

A graphical interface built with Tkinter lets the user write a program, run the analysis, and view the tokens and detected errors.

## 2. Technologies

| Technology | Purpose |
| --- | --- |
| Python 3 | Implementation language |
| Tkinter | Graphical user interface |
| Regular expressions | Lexical analysis |
| EBNF | Formal grammar description |

## 3. Project Structure

```text
codex/
├── compiler/
│   ├── lexer.py          # Lexical analyzer
│   ├── parser.py         # Syntax analyzer
│   └── semantic.py       # Semantic analyzer
├── docs/
│   └── grammar.ebnf      # Formal grammar of CODEX
├── interface/
│   └── app.py            # Graphical interface
├── tests/
│   ├── screenshots/      # Screenshots of the test results
│   ├── test_cases.md     # Test programs
│   └── test_report.md    # Test report
├── main.py               # Application entry point
└── README.md
```

| Component | Role |
| --- | --- |
| `lexer.py` | Converts source code into tokens (type, value, line, column) and reports lexical errors. |
| `parser.py` | Checks the token sequence against the grammar and reports syntax errors. |
| `semantic.py` | Checks undeclared or duplicate variables, type compatibility, invalid operations and condition types. |
| `app.py` | Tkinter interface: code editor, Analyze and Clear buttons, token table, phase results and error panel. |
| `grammar.ebnf` | Formal definition of the language in EBNF notation. |

## 4. Language Specification

**Data types:** `INT`, `FLOAT`, `STRING`, `BOOL`

**Keywords:** `START`, `END`, `READ`, `WRITE`, `IF`, `ELSE`, `WHILE`, `TRUE`, `FALSE`, `AND`, `OR`, `NOT`

**Operators:** `+` `-` `*` `/` `=` `==` `!=` `>` `<` `>=` `<=`

**Separators:** `;` `(` `)` `{` `}` `,`

**Supported instructions:** variable declaration, assignment, `READ` (input), `WRITE` (output), `IF / ELSE`, `WHILE`, arithmetic expressions and logical expressions.

### Example program

```text
START

INT age = 20;
FLOAT price = 55.5;
STRING name = "Massi";
BOOL active = TRUE;

age = age + 5;

WRITE(age);
WRITE(name);

IF (age >= 18) {
    WRITE(price);
} ELSE {
    WRITE(name);
}

WHILE (age < 30) {
    age = age + 1;
}

END
```

## 5. Detected Errors

| Phase | Errors detected |
| --- | --- |
| Lexical | Invalid characters and malformed tokens |
| Syntax | Missing semicolons, unmatched parentheses or braces, unexpected tokens |
| Semantic | Undeclared variables, duplicate declarations, type mismatches, invalid operations, incorrect condition types |

## 6. Testing

The compiler was tested with valid and invalid programs covering every required category.

| ID | Category | Type |
| --- | --- | --- |
| T01 | Variable declarations and assignments | Valid |
| T02 | Arithmetic expressions                | Valid |
| T03 | Input and output                      | Valid |
| T04 | Conditions and loops                  | Valid |
| T05 | Lexical errors                                | Invalid |
| T06 | Syntax errors                                 | Invalid |
| T07 | Semantic errors                               | Invalid |

Details are available in [`tests/test_cases.md`](tests/test_cases.md) and [`tests/test_report.md`](tests/test_report.md). Screenshots are stored in [`tests/screenshots/`](tests/screenshots/).

## 7. Installation and Usage

**Requirements:** Python 3.x (Tkinter is included with the standard Python installation).

```bash
python main.py
```

1. The CODEX interface opens.
2. Write or paste a program in the editor.
3. Click **Analyze** to run the three analysis phases.
4. Read the tokens, the result of each phase and the error panel.

## 8. Limitations

CODEX is an educational compiler. It covers lexical, syntax and semantic analysis only. It does not generate machine code and is not intended as a production compiler.

## test app if you need ________
### Steps to Launch the Application

**Prerequisites:**
- Windows 10/11
- Python 3.10 or newer

**Step 1: Download the project**
- Open the GitHub repository: https://github.com/MassinissaAgueni77/CODEX
- Click on **Code → Download ZIP**.
- Extract the downloaded ZIP file.

**Step 2: Open the project folder**
- Open the extracted `CODEX` folder.
- Open a terminal inside the project folder.

**Step 3: Launch the application**

Run the following command:

```bash
python interface/app.py
```

**Step 4: Use the compiler**
1. Write or paste a program in the source code editor.
2. Click **ANALYZE PROGRAM**.
3. View the recognized tokens.
4. Check lexical, syntax, and semantic analysis results.
5. Check the error panel for detected errors.

**Step 5: Clear the editor**
- Click **CLEAR** to reset the editor and analysis results.

## 9. Authors

- [Massinissa Agueni](https://github.com/MassinissaAgueni77)
- [Hocine Rezki](https://github.com/hocinerezki84-collab)
