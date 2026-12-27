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
| Docker (optional) | Containerized execution |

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
├── main.py               # Application entry point (opens the interface)
├── cli.py                # Console version (optional)
├── Dockerfile            # Docker image definition (optional)
├── .dockerignore
└── README.md
```

| Component | Role |
| --- | --- |
| `lexer.py` | Converts source code into tokens (type, value, line, column) and reports lexical errors. |
| `parser.py` | Checks the token sequence against the grammar and reports syntax errors. |
| `semantic.py` | Checks undeclared or duplicate variables, type compatibility, invalid operations and condition types. |
| `app.py` | Tkinter interface: code editor, Analyze and Clear buttons, token table, phase results and error panel. |
| `grammar.ebnf` | Formal definition of the language in EBNF notation. |
| `Dockerfile` | Builds an image that runs the CODEX interface in a container (optional). |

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

Details are available in [`tests/test.md/test_cases.md`](tests/test.md/test_cases.md) and [`tests/test.md/test_report.md`](tests/test.md/test_report.md). Screenshots are stored in [`tests/sreenshots/`](tests/sreenshots/).
## 7. Installation and Usage

### 7.1 Run with Python

**Requirements:** Python 3.x (Tkinter is included with the standard Python installation).

```bash
python main.py
```

The interface can also be started directly:

```bash
python interface/app.py
```

1. The CODEX interface opens.
2. Write or paste a program in the editor.
3. Click **Analyze** to run the three analysis phases.
4. Read the tokens, the result of each phase and the error panel.

A console version without the interface is also available:

```bash
python cli.py
```

### 7.2 Run with Docker (optional)

CODEX has a Tkinter graphical interface, so the container needs access to an X server to display its window.

**Build the image** (from the project folder):

```bash
docker build -t codex .
```

**Windows:** install [VcXsrv](https://sourceforge.net/projects/vcxsrv/), start **XLaunch** with *Disable access control* enabled, then run:

```bash
docker run -it --rm -e DISPLAY=host.docker.internal:0.0 codex
```

**Linux:**

```bash
xhost +local:docker
docker run -it --rm -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix codex
```

**macOS:** install XQuartz, allow connections from network clients, then run:

```bash
xhost + 127.0.0.1
docker run -it --rm -e DISPLAY=host.docker.internal:0 codex
```

The CODEX window opens exactly as with `python main.py`.

## 8. Limitations

CODEX is an educational compiler. It covers lexical, syntax and semantic analysis only. It does not generate machine code and is not intended as a production compiler.

## 9. Authors

- [Massinissa Agueni](https://github.com/MassinissaAgueni77)
- [Hocine Rezki](https://github.com/hocinerezki84-collab)
