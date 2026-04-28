import tkinter as tk
from database import connect

def report_screen(root):
    frame = tk.Frame(root)
    frame.pack()

    tk.Label(frame, text="Books Report").pack()

    listbox = tk.Listbox(frame, width=50)
    listbox.pack()

    conn = connect()
    cur = conn.cursor()

    for row in cur.execute("SELECT name, author, available FROM books"):
        status = "Available" if row[2] == 1 else "Issued"
        listbox.insert(tk.END, f"{row[0]} - {row[1]} - {status}")