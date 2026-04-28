import tkinter as tk
from database import connect

def login_screen(root):
    frame = tk.Frame(root)
    frame.pack()

    tk.Label(frame, text="Login").pack()

    username = tk.Entry(frame)
    username.pack()

    password = tk.Entry(frame, show="*")  # hidden password
    password.pack()

    def login():
        conn = connect()
        cur = conn.cursor()
        cur.execute("SELECT role FROM users WHERE username=? AND password=?",
                    (username.get(), password.get()))
        result = cur.fetchone()

        if result:
            role = result[0]
            frame.destroy()
            if role == "admin":
                from admin import admin_panel
                admin_panel(root)
            else:
                from user import user_panel
                user_panel(root)
        else:
            tk.Label(frame, text="Invalid Login").pack()

    tk.Button(frame, text="Login", command=login).pack()