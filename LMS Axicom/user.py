import tkinter as tk

def user_panel(root):
    frame = tk.Frame(root)
    frame.pack()

    tk.Label(frame, text="User Panel").pack()

    tk.Button(frame, text="Transactions",
              command=lambda: open_module(root, "transactions")).pack()

    tk.Button(frame, text="Reports",
              command=lambda: open_module(root, "reports")).pack()

def open_module(root, module):
    if module == "transactions":
        from transactions import transaction_screen
        transaction_screen(root)
    elif module == "reports":
        from reports import report_screen
        report_screen(root)