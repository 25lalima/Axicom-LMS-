import tkinter as tk
from database import connect

def maintenance_screen(root):
    frame = tk.Frame(root)
    frame.pack()

    tk.Label(frame, text="Add Book").pack()

    type_var = tk.StringVar(value="book")

    tk.Radiobutton(frame, text="Book", variable=type_var, value="book").pack()
    tk.Radiobutton(frame, text="Movie", variable=type_var, value="movie").pack()

    name = tk.Entry(frame)
    name.pack()

    author = tk.Entry(frame)
    author.pack()

    msg = tk.Label(frame, text="")
    msg.pack()

    def add_book():
        if not name.get() or not author.get():
            msg.config(text="All fields required")
            return

        conn = connect()
        cur = conn.cursor()

        cur.execute("INSERT INTO books(name, author, available) VALUES (?, ?, 1)",
                    (name.get(), author.get()))
        conn.commit()

        msg.config(text="Book Added")

    tk.Button(frame, text="Add", command=add_book).pack()