"""CODEX - application entry point (opens the graphical interface)."""
import tkinter as tk

from interface.app import CodexApp


def main():
    # Works whether CodexApp is a Tk subclass or a class that receives a root window.
    if issubclass(CodexApp, tk.Tk):
        app = CodexApp()
        app.mainloop()
    else:
        root = tk.Tk()
        CodexApp(root)
        root.mainloop()


if __name__ == "__main__":
    main()
