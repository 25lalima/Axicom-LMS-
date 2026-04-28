import tkinter as tk
from database import setup
from login import login_screen

root = tk.Tk()
root.title("Library System")

setup()
login_screen(root)

root.mainloop()