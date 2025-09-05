import tkinter as tk
from tkinter import messagebox, simpledialog
from librarian import add_book, register_member, issue_book, return_book, overdue_list

def librarian_dashboard():
    root = tk.Tk()
    root.title("📚 Library Management System")
    root.geometry("400x400")

    tk.Label(root, text="=== Librarian Dashboard ===", font=("Arial", 14, "bold")).pack(pady=10)

    tk.Button(root, text="➕ Add Book", width=25, command=lambda: add_book_ui(root)).pack(pady=5)
    tk.Button(root, text="👤 Register Member", width=25, command=lambda: register_member_ui(root)).pack(pady=5)
    tk.Button(root, text="📖 Issue Book", width=25, command=lambda: issue_book_ui(root)).pack(pady=5)
    tk.Button(root, text="📦 Return Book", width=25, command=lambda: return_book_ui(root)).pack(pady=5)
    tk.Button(root, text="⏰ Overdue List", width=25, command=lambda: overdue_list_ui(root)).pack(pady=5)
    tk.Button(root, text="🚪 Logout", width=25, command=root.destroy).pack(pady=20)

    root.mainloop()

def add_book_ui(root):
    isbn = simpledialog.askstring("Add Book", "ISBN:")
    title = simpledialog.askstring("Add Book", "Title:")
    author = simpledialog.askstring("Add Book", "Author:")
    copies = simpledialog.askinteger("Add Book", "Total Copies:")
    if isbn and title and author and copies:
        add_book(isbn, title, author, copies)
        messagebox.showinfo("Success", "Book added ✅")

def register_member_ui(root):
    name = simpledialog.askstring("Register Member", "Name:")
    email = simpledialog.askstring("Register Member", "Email:")
    password = simpledialog.askstring("Register Member", "Password:", show="*")
    if name and email and password:
        member_id = register_member(name, email, password)
        messagebox.showinfo("Success", f"Member registered with ID {member_id}")

def issue_book_ui(root):
    isbn = simpledialog.askstring("Issue Book", "ISBN:")
    member_id = simpledialog.askstring("Issue Book", "Member ID:")
    result = issue_book(isbn, member_id)
    messagebox.showinfo("Result", result)

def return_book_ui(root):
    loan_id = simpledialog.askstring("Return Book", "Loan ID:")
    result = return_book(loan_id)
    messagebox.showinfo("Result", result)

def overdue_list_ui(root):
    overdue = overdue_list()
    if overdue:
        messagebox.showwarning("Overdue Books", "\n".join(overdue))
    else:
        messagebox.showinfo("Overdue Books", "No overdue books 🎉")

if __name__ == "__main__":
    librarian_dashboard()
