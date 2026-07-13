import subprocess
import sys
import random
import string
import tkinter as tk
from tkinter import messagebox
import pyperclip

def copypasswd():
    length = 20
    words = string.ascii_letters + string.digits + "!@#$%^&*"
    passwrd = ''.join(random.choice(words) for i in range(length))

    root = tk.Tk()
    root.withdraw()

    pyperclip.copy(passwrd)
    messagebox.showinfo(title="Password", message=f"Password: {passwrd}\n\n(Copied to clipboard)")

    root.destroy()


copypasswd()