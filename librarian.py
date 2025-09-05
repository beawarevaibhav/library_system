from utils import read_csv, write_csv, today
from datetime import datetime, timedelta
import bcrypt

def add_book(isbn, title, author, copies):
    books = read_csv("books.csv")
    books.append({
        "ISBN": isbn,
        "Title": title,
        "Author": author,
        "CopiesTotal": copies,
        "CopiesAvailable": copies
    })
    write_csv("books.csv", books[0].keys() if books else ["ISBN","Title","Author","CopiesTotal","CopiesAvailable"], books)

def register_member(name, email, password):
    members = read_csv("members.csv")
    member_id = str(1000 + len(members))
    hash_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    members.append({
        "MemberID": member_id,
        "Name": name,
        "PasswordHash": hash_pw,
        "Email": email,
        "JoinDate": today()
    })
    write_csv("members.csv", members[0].keys() if members else ["MemberID","Name","PasswordHash","Email","JoinDate"], members)
    return member_id

def issue_book(isbn, member_id):
    books = read_csv("books.csv")
    loans = read_csv("loans.csv")

    for book in books:
        if book["ISBN"] == isbn and int(book["CopiesAvailable"]) > 0:
            loan_id = str(1000 + len(loans))
            issue_date = datetime.today()
            due_date = issue_date + timedelta(days=14)

            loans.append({
                "LoanID": loan_id,
                "MemberID": member_id,
                "ISBN": isbn,
                "IssueDate": issue_date.strftime("%Y-%m-%d"),
                "DueDate": due_date.strftime("%Y-%m-%d"),
                "ReturnDate": ""
            })

            book["CopiesAvailable"] = str(int(book["CopiesAvailable"]) - 1)
            write_csv("books.csv", books[0].keys(), books)
            write_csv("loans.csv", loans[0].keys() if loans else ["LoanID","MemberID","ISBN","IssueDate","DueDate","ReturnDate"], loans)
            return f"✅ Book issued. Due on {due_date.strftime('%d-%b-%Y')}"
    return "❌ Book not available."

def return_book(loan_id):
    books = read_csv("books.csv")
    loans = read_csv("loans.csv")

    for loan in loans:
        if loan["LoanID"] == loan_id and loan["ReturnDate"] == "":
            loan["ReturnDate"] = today()
            for book in books:
                if book["ISBN"] == loan["ISBN"]:
                    book["CopiesAvailable"] = str(int(book["CopiesAvailable"]) + 1)
            write_csv("books.csv", books[0].keys(), books)
            write_csv("loans.csv", loans[0].keys(), loans)
            return "✅ Book returned."
    return "❌ Loan not found."

def overdue_list():
    loans = read_csv("loans.csv")
    overdue = []
    for loan in loans:
        if loan["ReturnDate"] == "" and loan["DueDate"] < today():
            overdue.append(f"Loan {loan['LoanID']} | Member {loan['MemberID']} | ISBN {loan['ISBN']} | Due {loan['DueDate']}")
    return overdue
