import tkinter as tk
from tkinter import ttk
import ctypes

from perevod import to_russian, to_english


def create_gui():
    root = tk.Tk()

    root.title("Keyboard Fixer")
    root.geometry("700x500")
    root.minsize(600, 400)

    BG_COLOR = "#0d0d0d"        
    TEXT_COLOR = "#ffffff"       
    INPUT_BG = "#1a1a1a"          
    BUTTON_COLOR = "#1677ff"      
    BUTTON_HOVER = "#3388ff"      

    root.configure(bg=BG_COLOR)

    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "TLabel",
        background=BG_COLOR,
        foreground=TEXT_COLOR
    )

    style.configure(
        "TFrame",
        background=BG_COLOR
    )

    style.configure(
        "TButton",
        background=BUTTON_COLOR,
        foreground=TEXT_COLOR,
        font=("Arial", 10, "bold"),
        borderwidth=0,
        padding=(12, 8)
    )

    style.map(
        "TButton",
        background=[
            ("active", BUTTON_HOVER),
            ("pressed", "#0d5dcc")
        ],
        foreground=[
            ("active", TEXT_COLOR)
        ]
    )

    title = ttk.Label(
        root,
        text="Keyboard Fixer",
        font=("Arial", 24, "bold")
    )
    title.pack(pady=(20, 5))

    subtitle = ttk.Label(
        root,
        text="Исправление неправильной раскладки",
        font=("Arial", 10)
    )
    subtitle.pack(pady=(0, 15))

    ttk.Label(
        root,
        text="Текст:",
        font=("Arial", 11, "bold")
    ).pack(anchor="w", padx=25)

    input_text = tk.Text(
        root,
        height=7,
        font=("Consolas", 13),
        wrap="word",
        bg=INPUT_BG,
        fg=TEXT_COLOR,
        insertbackground=TEXT_COLOR,
        selectbackground=BUTTON_COLOR,
        selectforeground=TEXT_COLOR,
        relief="flat",
        borderwidth=0,
        padx=10,
        pady=10
    )

    input_text.pack(
        fill="both",
        padx=25,
        pady=5
    )

    buttons = ttk.Frame(root)
    buttons.pack(pady=10)

    def convert_to_russian():
        text = input_text.get("1.0", tk.END)
        result = to_russian(text)

        output_text.delete("1.0", tk.END)
        output_text.insert("1.0", result)

    def convert_to_english():
        text = input_text.get("1.0", tk.END)
        result = to_english(text)

        output_text.delete("1.0", tk.END)
        output_text.insert("1.0", result)

    def clear():
        input_text.delete("1.0", tk.END)
        output_text.delete("1.0", tk.END)

    ttk.Button(
        buttons,
        text="Исправить → RU",
        command=convert_to_russian
    ).pack(side="left", padx=5)

    ttk.Button(
        buttons,
        text="Исправить → EN",
        command=convert_to_english
    ).pack(side="left", padx=5)

    ttk.Button(
        buttons,
        text="Очистить",
        command=clear
    ).pack(side="left", padx=5)

    ttk.Label(
        root,
        text="Результат:",
        font=("Arial", 11, "bold")
    ).pack(anchor="w", padx=25)

    output_text = tk.Text(
        root,
        height=7,
        font=("Consolas", 13),
        wrap="word",
        bg=INPUT_BG,
        fg=TEXT_COLOR,
        insertbackground=TEXT_COLOR,
        selectbackground=BUTTON_COLOR,
        selectforeground=TEXT_COLOR,
        relief="flat",
        borderwidth=0,
        padx=10,
        pady=10
    )

    output_text.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=(5, 20)
    )

    root.mainloop()


if __name__ == "__main__":
    create_gui()