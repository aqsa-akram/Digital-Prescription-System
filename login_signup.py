# login_signup.py
import tkinter as tk
from tkinter import messagebox
import pyodbc

# Database connection;p/
def get_connection():
    return pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=localhost;'
        'DATABASE=digital_prescription;'
        'Trusted_Connection=yes;'
    )

def signup():
    fname = entry_fname.get()
    lname = entry_lname.get()
    email = entry_email.get()
    password = entry_password.get()

    if fname and lname and email and password:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (first_name, last_name, email, password) VALUES (?, ?, ?, ?)",
                       (fname, lname, email, password))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Signup successful!")
    else:
        messagebox.showerror("Error", "All fields are required.")

def login():
    email = entry_login_email.get() 
    password = entry_login_password.get()

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
    result = cursor.fetchone()
    conn.close()

    if result:
        messagebox.showinfo("Success", "Login successful!")
        root.destroy()
        #import main_dashboard
    else:
        messagebox.showerror("Failed", "Invalid email or password.")

root = tk.Tk()
root.title("Login / Signup")
root.geometry("700x500")
root.configure(bg="#fce4ec")

# Signup Frame
signup_frame = tk.LabelFrame(root, text="Signup", padx=40, pady=40, bg="#f8bbd0")
signup_frame.place(x=40, y=50)

tk.Label(signup_frame, text="First Name:", bg="#f8bbd0").grid(row=0, column=0, sticky="w")
entry_fname = tk.Entry(signup_frame, width=30)
entry_fname.grid(row=0, column=1)

tk.Label(signup_frame, text="Last Name:", bg="#f8bbd0").grid(row=1, column=0, sticky="w")
entry_lname = tk.Entry(signup_frame, width=30)
entry_lname.grid(row=1, column=1)

tk.Label(signup_frame, text="Email:", bg="#f8bbd0").grid(row=2, column=0, sticky="w")
entry_email = tk.Entry(signup_frame, width=30)
entry_email.grid(row=2, column=1)

tk.Label(signup_frame, text="Password:", bg="#f8bbd0").grid(row=3, column=0, sticky="w")
entry_password = tk.Entry(signup_frame, show='*', width=30)
entry_password.grid(row=3, column=1)

tk.Button(signup_frame, text="Signup", command=signup, bg="#c2185b", fg="white").grid(row=4, columnspan=2, pady=10)

# Login Frame
login_frame = tk.LabelFrame(root, text="Login", padx=20, pady=20, bg="#f8bbd0")
login_frame.place(x=380, y=50)

tk.Label(login_frame, text="Email:", bg="#f8bbd0").grid(row=0, column=0, sticky="w")
entry_login_email = tk.Entry(login_frame, width=30)
entry_login_email.grid(row=0, column=1)

tk.Label(login_frame, text="Password:", bg="#f8bbd0").grid(row=1, column=0, sticky="w")
entry_login_password = tk.Entry(login_frame, show='*', width=30)
entry_login_password.grid(row=1, column=1)

tk.Button(login_frame, text="Login", command=login, bg="#7b1fa2", fg="white").grid(row=2, columnspan=2, pady=10)

root.mainloop()

