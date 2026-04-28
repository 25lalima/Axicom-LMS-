import tkinter as tk

def admin_panel(root):
    frame = tk.Frame(root)
    frame.pack()

    tk.Label(frame, text="Admin Panel").pack()

    tk.Button(frame, text="Maintenance",
              command=lambda: open_module(root, "maintenance")).pack()

    tk.Button(frame, text="Transactions",
              command=lambda: open_module(root, "transactions")).pack()

    tk.Button(frame, text="Reports",
              command=lambda: open_module(root, "reports")).pack()

def open_module(root, module):
    if module == "maintenance":
        from maintenance import maintenance_screen
        maintenance_screen(root)
    elif module == "transactions":
        from transactions import transaction_screen
        transaction_screen(root)
    elif module == "reports":
        from reports import report_screen
        report_screen(root)