import tkinter as tk
from tkinter import messagebox
import pyodbc

def get_connection():
    return pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=localhost;'
        'DATABASE=digital_prescription;'
        'Trusted_Connection=yes;'
    )

def start_auth(role):
    def login():
        email = entry_email.get()
        password = entry_password.get()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email=? AND password=? AND role=?", (email, password, role))
        result = cursor.fetchone()
        conn.close()
        if result:
            messagebox.showinfo("Success", f"{role} logged in successfully!")
            root.destroy()
            __import__(role.lower())
        else:
            messagebox.showerror("Error", "Invalid credentials.")

    def signup():
        fname = entry_fname.get()
        lname = entry_lname.get()
        email = entry_email.get()
        password = entry_password.get()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (first_name, last_name, email, password, role) VALUES (?, ?, ?, ?, ?)",
                       (fname, lname, email, password, role))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", f"{role} signed up successfully!")

    root = tk.Tk()
    root.title(f"{role} Authentication")
    root.geometry("600x500")
    root.configure(bg="#fce4ec")

    title = tk.Label(root, text=f"{role} Login / Signup", font=("Helvetica", 18, "bold"), bg="#fce4ec", fg="#880e4f")
    title.pack(pady=20)

    frame = tk.Frame(root, bg="#fce4ec")
    frame.pack(pady=10)

    tk.Label(frame, text="First Name:", bg="#fce4ec").grid(row=0, column=0, sticky="e")
    entry_fname = tk.Entry(frame)
    entry_fname.grid(row=0, column=1)

    tk.Label(frame, text="Last Name:", bg="#fce4ec").grid(row=1, column=0, sticky="e")
    entry_lname = tk.Entry(frame)
    entry_lname.grid(row=1, column=1)

    tk.Label(frame, text="Email:", bg="#fce4ec").grid(row=2, column=0, sticky="e")
    entry_email = tk.Entry(frame)
    entry_email.grid(row=2, column=1)

    tk.Label(frame, text="Password:", bg="#fce4ec").grid(row=3, column=0, sticky="e")
    entry_password = tk.Entry(frame, show="*")
    entry_password.grid(row=3, column=1)

    signup_btn = tk.Button(root, text="Signup", command=signup, bg="#d81b60", fg="white", width=10)
    signup_btn.pack(pady=10)

    login_btn = tk.Button(root, text="Login", command=login, bg="#8e24aa", fg="white", width=10)
    login_btn.pack(pady=10)

    root.mainloop()
