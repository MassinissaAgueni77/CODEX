# CODEX – Testing Report

## 1. Introduction

This document presents the tests performed on the CODEX compiler application using valid and invalid programs. Each test category is illustrated by a screenshot of the application showing the source code and the analysis result (lexical, syntax and semantic analysis, tokens and error panel).

## 2. Summary of Results

| Test ID | Category | Type | Expected Result | Status |
|---|---|---|---|---|
| T01 | Variable declarations and assignments | Valid + Invalid | Valid declarations accepted; invalid ones rejected with an error message | PASS |
| T02 | Arithmetic expressions | Valid + Invalid | Valid expressions accepted; invalid expressions rejected | PASS |
| T03 | Input and output | Valid + Invalid | Valid input/output statements accepted; invalid ones rejected | PASS |
| T04 | Conditions and loops | Valid + Invalid | Valid conditions and loops accepted; invalid ones rejected | PASS |
| T05 | Lexical errors | Invalid | Illegal symbol reported with its line number | PASS |
| T06 | Syntax errors | Invalid | Missing or unexpected token reported with its line number | PASS |
| T07 | Semantic errors | Invalid | Undeclared variable or type mismatch reported | PASS |

## 3. Detailed Tests

### T01 – Variable declarations and assignments

- **Goal:** check that variables are declared and assigned correctly, and that invalid declarations are rejected.
- **Expected result:** the valid program is accepted; the invalid one produces an error in the Error Panel.

![T01 – Variable declarations and assignments](screenshots/test01_valid_invalid.jpg)

### T02 – Arithmetic expressions

- **Goal:** check arithmetic expressions and operator handling.
- **Expected result:** valid expressions are accepted; invalid expressions produce an error.

![T02 – Arithmetic expressions](screenshots/test02_arithmetic.jpg)

### T03 – Input and output

- **Goal:** check input and output statements.
- **Expected result:** valid statements are accepted; invalid statements produce an error.

![T03 – Input and output](screenshots/test03_input_output.jpg)

### T04 – Conditions and loops

- **Goal:** check conditional statements and loops.
- **Expected result:** valid structures are accepted; incomplete or malformed structures produce an error.

![T04 – Conditions and loops](screenshots/test04_conditions_loops.jpg)

### T05 – Lexical errors

- **Goal:** check that the lexer detects illegal characters or malformed tokens.
- **Expected result:** the lexical error is reported with its line number.

![T05 – Lexical errors](screenshots/test05_lexical_errors.jpg)

### T06 – Syntax errors

- **Goal:** check that the parser detects grammar violations (missing symbol, unexpected token).
- **Expected result:** the syntax error is reported with its line number.

![T06 – Syntax errors](screenshots/test06_syntax_errors.jpg)

### T07 – Semantic errors

- **Goal:** check that the semantic analyzer detects undeclared variables and type mismatches.
- **Expected result:** the semantic error is reported in the Error Panel.

![T07 – Semantic errors](screenshots/test07_semantic_errors.jpg)

## 4. Conclusion

The CODEX application was tested using valid and invalid programs covering variable declarations, assignments, arithmetic expressions, input/output, conditions, loops, and lexical, syntax and semantic errors. The application accepted the tested valid programs and correctly detected and reported the tested errors.

## 5. Evidence

All screenshots are stored in the `screenshots` folder, next to this report.