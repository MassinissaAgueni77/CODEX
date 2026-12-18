import sys
from pathlib import Path
import tkinter as tk
from tkinter import ttk

# Add the project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from compiler.lexer import analyser_lexicalement
from compiler.parser import Parser, ParserError
from compiler.semantic import SemanticAnalyzer


class CodexApp:

    def __init__(self, root):
        self.root = root
        self.root.title("CODEX - Interactive Compiler")
        self.root.geometry("1150x750")
        self.root.minsize(900, 600)
        self.root.configure(bg="#f3f4f6")

        self.create_styles()
        self.create_interface()
        self.insert_example()

    def create_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="#172554",
            rowheight=27,
            fieldbackground="white",
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#172554",
            foreground="white",
            font=("Arial", 10, "bold")
        )

        style.configure(
            "TButton",
            font=("Arial", 10, "bold"),
            padding=8
        )

    def create_interface(self):

        header = tk.Frame(self.root, bg="#172554", height=65)
        header.pack(fill="x")

        tk.Label(
            header,
            text="CODEX COMPILER",
            font=("Arial", 21, "bold"),
            fg="white",
            bg="#172554"
        ).pack(side="left", padx=25, pady=15)

        tk.Label(
            header,
            text="Interactive Programming Language Analyzer",
            font=("Arial", 10),
            fg="#bfdbfe",
            bg="#172554"
        ).pack(side="right", padx=25)

        main = tk.Frame(self.root, bg="#f3f4f6")
        main.pack(fill="both", expand=True, padx=15, pady=12)

        tk.Label(
            main,
            text="SOURCE CODE EDITOR",
            font=("Arial", 12, "bold"),
            fg="#172554",
            bg="#f3f4f6"
        ).pack(anchor="w", pady=(0, 7))

        editor_frame = tk.Frame(main, bg="white")
        editor_frame.pack(fill="both", expand=True)

        self.source_editor = tk.Text(
            editor_frame,
            height=8,
            font=("Consolas", 12),
            bg="#ffffff",
            fg="#172554",
            insertbackground="#172554",
            padx=12,
            pady=10,
            undo=True,
            wrap="none"
        )
        self.source_editor.pack(
            side="left", fill="both", expand=True
        )

        editor_scroll = ttk.Scrollbar(
            editor_frame,
            orient="vertical",
            command=self.source_editor.yview
        )
        editor_scroll.pack(side="right", fill="y")
        self.source_editor.configure(
            yscrollcommand=editor_scroll.set
        )

        button_frame = tk.Frame(main, bg="#f3f4f6")
        button_frame.pack(fill="x", pady=10)

        ttk.Button(
            button_frame,
            text="ANALYZE PROGRAM",
            command=self.analyze_program
        ).pack(side="left")

        ttk.Button(
            button_frame,
            text="CLEAR",
            command=self.clear_all
        ).pack(side="left", padx=10)

        results_frame = tk.LabelFrame(
            main,
            text="ANALYSIS RESULTS",
            font=("Arial", 11, "bold"),
            fg="#172554",
            bg="#f3f4f6",
            padx=10,
            pady=10
        )
        results_frame.pack(fill="x", pady=5)

        self.lexical_result = self.create_result_label(
            results_frame, "Lexical Analysis: Not executed"
        )

        self.syntax_result = self.create_result_label(
            results_frame, "Syntax Analysis: Not executed"
        )

        self.semantic_result = self.create_result_label(
            results_frame, "Semantic Analysis: Not executed"
        )

        tk.Label(
            main,
            text="RECOGNIZED TOKENS",
            font=("Arial", 12, "bold"),
            fg="#172554",
            bg="#f3f4f6"
        ).pack(anchor="w", pady=(10, 5))

        table_frame = tk.Frame(main)
        table_frame.pack(fill="x", expand=False)

        columns = ("type", "value", "line", "column")

        self.token_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=5
        )

        self.token_table.heading("type", text="Token Type")
        self.token_table.heading("value", text="Value")
        self.token_table.heading("line", text="Line")
        self.token_table.heading("column", text="Column")

        self.token_table.column("type", width=180)
        self.token_table.column("value", width=250)
        self.token_table.column("line", width=100)
        self.token_table.column("column", width=100)

        self.token_table.pack(
            side="left", fill="both", expand=True
        )

        table_scroll = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.token_table.yview
        )
        table_scroll.pack(side="right", fill="y")

        self.token_table.configure(
            yscrollcommand=table_scroll.set
        )

        tk.Label(
            main,
            text="ERROR PANEL",
            font=("Arial", 12, "bold"),
            fg="#991b1b",
            bg="#f3f4f6"
        ).pack(anchor="w", pady=(10, 5))

        self.error_panel = tk.Text(
            main,
            height=5,
            font=("Consolas", 10),
            bg="#fff1f2",
            fg="#991b1b",
            padx=10,
            pady=8,
            state="disabled"
        )
        self.error_panel.pack(fill="x")

        tk.Label(
            self.root,
            text="CODEX - Mini Interactive Programming Language",
            bg="#172554",
            fg="white",
            font=("Arial", 9)
        ).pack(fill="x", ipady=7)

    def create_result_label(self, parent, text):
        label = tk.Label(
            parent,
            text=text,
            font=("Arial", 10, "bold"),
            bg="#f3f4f6",
            fg="#475569",
            anchor="w"
        )
        label.pack(fill="x", pady=3)
        return label

    def insert_example(self):
        example = '''START

INT age = 20;
FLOAT price = 55;
STRING name = "Massi";
BOOL active = TRUE;

READ(age);
WRITE(name);
WRITE(age + 10);

IF (age >= 18) {
    WRITE("Adult");
} ELSE {
    WRITE("Minor");
}

WHILE (age > 0) {
    age = age - 1;
}

END'''

        self.source_editor.insert("1.0", example)

    def set_result(self, label, stage, success):
        if success:
            label.config(
                text=f"{stage}: SUCCESS",
                fg="#15803d"
            )
        else:
            label.config(
                text=f"{stage}: FAILED",
                fg="#dc2626"
            )

    def add_error(self, message):
        # str() : accepte tout type de message
        self.error_panel.config(state="normal")
        self.error_panel.insert("end", str(message) + "\n")
        self.error_panel.config(state="disabled")

    def analyze_program(self):

        for item in self.token_table.get_children():
            self.token_table.delete(item)

        self.error_panel.config(state="normal")
        self.error_panel.delete("1.0", "end")
        self.error_panel.config(state="disabled")

        self.lexical_result.config(
            text="Lexical Analysis: Running...",
            fg="#475569"
        )
        self.syntax_result.config(
            text="Syntax Analysis: Not executed",
            fg="#475569"
        )
        self.semantic_result.config(
            text="Semantic Analysis: Not executed",
            fg="#475569"
        )

        source_code = self.source_editor.get("1.0", "end-1c")

        if not source_code.strip():
            self.add_error("Error: Source code is empty.")
            self.set_result(
                self.lexical_result, "Lexical Analysis", False
            )
            return

        # 1. Lexical Analysis
        tokens, lexical_errors = analyser_lexicalement(source_code)

        for token in tokens:
            if token["type"] == "EOF":
                continue  # le token de fin n'est pas affiché

            self.token_table.insert(
                "",
                "end",
                values=(
                    token["type"],
                    token["lexeme"],
                    token["ligne"],
                    token["colonne"]
                )
            )

        if lexical_errors:
            self.set_result(
                self.lexical_result, "Lexical Analysis", False
            )

            for error in lexical_errors:
                self.add_error(
                    f"Lexical Error at line {error['ligne']}, "
                    f"column {error['colonne']}: {error['message']}"
                )

            self.syntax_result.config(
                text="Syntax Analysis: Not executed",
                fg="#475569"
            )
            self.semantic_result.config(
                text="Semantic Analysis: Not executed",
                fg="#475569"
            )
            return

        self.set_result(
            self.lexical_result, "Lexical Analysis", True
        )

        # 2. Syntax Analysis with error recovery
        try:
            parser = Parser(tokens)
            parser.parse()

            if parser.errors:
                self.set_result(
                    self.syntax_result,
                    "Syntax Analysis",
                    False
                )

                for error in parser.errors:
                    self.add_error(f"Syntax Error: {error}")

                self.semantic_result.config(
                    text="Semantic Analysis: Not executed",
                    fg="#475569"
                )
                return

            self.set_result(
                self.syntax_result, "Syntax Analysis", True
            )

        except ParserError as error:
            self.set_result(
                self.syntax_result, "Syntax Analysis", False
            )
            self.add_error(f"Syntax Error: {error}")

            self.semantic_result.config(
                text="Semantic Analysis: Not executed",
                fg="#475569"
            )
            return

        # 3. Semantic Analysis
        try:
            semantic = SemanticAnalyzer(tokens)
            semantic.analyze()

            if semantic.errors:
                self.set_result(
                    self.semantic_result,
                    "Semantic Analysis",
                    False
                )

                for error in semantic.errors:
                    self.add_error(f"Semantic Error: {error}")

            else:
                self.set_result(
                    self.semantic_result,
                    "Semantic Analysis",
                    True
                )

        except Exception as error:
            self.set_result(
                self.semantic_result,
                "Semantic Analysis",
                False
            )
            self.add_error(f"Semantic Error: {error}")

    def clear_all(self):
        self.source_editor.delete("1.0", "end")

        for item in self.token_table.get_children():
            self.token_table.delete(item)

        self.error_panel.config(state="normal")
        self.error_panel.delete("1.0", "end")
        self.error_panel.config(state="disabled")

        self.lexical_result.config(
            text="Lexical Analysis: Not executed",
            fg="#475569"
        )
        self.syntax_result.config(
            text="Syntax Analysis: Not executed",
            fg="#475569"
        )
        self.semantic_result.config(
            text="Semantic Analysis: Not executed",
            fg="#475569"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = CodexApp(root)
    root.mainloop()
