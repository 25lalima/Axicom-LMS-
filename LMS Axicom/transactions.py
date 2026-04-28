import tkinter as tk
from database import connect
from datetime import datetime, timedelta

def transaction_screen(root):
    frame = tk.Frame(root)
    frame.pack()

    tk.Label(frame, text="Search Book").pack()

    search = tk.Entry(frame)
    search.pack()

    msg = tk.Label(frame, text="")
    msg.pack()

    selected_book = tk.IntVar()

    result_frame = tk.Frame(frame)
    result_frame.pack()

    # 🔍 SEARCH (RADIO BUTTON)
    def search_book():
        if not search.get():
            msg.config(text="Enter book name")
            return

        for w in result_frame.winfo_children():
            w.destroy()

        conn = connect()
        cur = conn.cursor()

        cur.execute("SELECT id, name FROM books WHERE name LIKE ? AND available=1",
                    ('%' + search.get() + '%',))

        for row in cur.fetchall():
            tk.Radiobutton(result_frame, text=row[1],
                           variable=selected_book, value=row[0]).pack()

    # 📕 ISSUE BOOK
    def issue_book():
        if selected_book.get() == 0:
            msg.config(text="Select a book")
            return

        issue_date = datetime.today()
        return_date = issue_date + timedelta(days=15)

        conn = connect()
        cur = conn.cursor()

        cur.execute("SELECT name, author FROM books WHERE id=?",
                    (selected_book.get(),))
        book = cur.fetchone()

        cur.execute("""
        INSERT INTO transactions(book_id, book_name, author, issue_date, return_date, returned, fine)
        VALUES (?, ?, ?, ?, ?, 0, 0)
        """, (selected_book.get(), book[0], book[1], issue_date, return_date))

        cur.execute("UPDATE books SET available=0 WHERE id=?",
                    (selected_book.get(),))

        conn.commit()
        msg.config(text="Book Issued")

    # 🔄 RETURN BOOK
    def return_book():
        conn = connect()
        cur = conn.cursor()

        cur.execute("SELECT id, return_date, book_id FROM transactions WHERE returned=0")
        data = cur.fetchone()

        if not data:
            msg.config(text="No books issued")
            return

        tid, due_date, book_id = data

        due_date = datetime.strptime(due_date, "%Y-%m-%d %H:%M:%S")
        today = datetime.today()

        fine = 0
        if today > due_date:
            fine = (today - due_date).days * 5

        cur.execute("""
        UPDATE transactions
        SET actual_return=?, fine=?
        WHERE id=?
        """, (today, fine, tid))

        conn.commit()

        open_fine_window(tid, fine, book_id)

    # 💰 FINE PAGE (CHECKBOX)
    def open_fine_window(tid, fine, book_id):
        win = tk.Toplevel()
        win.title("Fine Payment")

        tk.Label(win, text=f"Fine: ₹{fine}").pack()

        paid = tk.IntVar()
        tk.Checkbutton(win, text="Fine Paid", variable=paid).pack()

        def confirm():
            if fine > 0 and paid.get() == 0:
                tk.Label(win, text="Please pay fine").pack()
                return

            conn = connect()
            cur = conn.cursor()

            cur.execute("UPDATE transactions SET returned=1 WHERE id=?", (tid,))
            cur.execute("UPDATE books SET available=1 WHERE id=?", (book_id,))
            conn.commit()

            tk.Label(win, text="Return Completed").pack()

        tk.Button(win, text="Confirm", command=confirm).pack()

    tk.Button(frame, text="Search", command=search_book).pack()
    tk.Button(frame, text="Issue Book", command=issue_book).pack()
    tk.Button(frame, text="Return Book", command=return_book).pack()