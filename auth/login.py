import tkinter as tk
from utils.styles import *

class LoginWindow:

    def __init__(self):

        self.root = tk.Tk()
        self.root.title("TeamForge")
        self.root.geometry("1000x600")
        self.root.configure(bg=BACKGROUND)
        self.root.resizable(False, False)

        self.build_ui()

        self.root.mainloop()

    def build_ui(self):

        title = tk.Label(
            self.root,
            text="TeamForge",
            font=TITLE_FONT,
            bg=BACKGROUND,
            fg=PRIMARY
        )

        title.pack(pady=40)

        tk.Label(
            self.root,
            text="Email",
            bg=BACKGROUND,
            font=FONT
        ).pack()

        self.email = tk.Entry(self.root, width=35)
        self.email.pack(pady=10)

        tk.Label(
            self.root,
            text="Password",
            bg=BACKGROUND,
            font=FONT
        ).pack()

        self.password = tk.Entry(
            self.root,
            show="*",
            width=35
        )

        self.password.pack(pady=10)

        tk.Button(
            self.root,
            text="Login",
            bg=PRIMARY,
            fg="white",
            font=BUTTON_FONT,
            width=20
        ).pack(pady=30)