# # # # # # # # import tkinter as tk
# # # # # # # # from tkinter import messagebox
# # # # # # # # from PIL import Image, ImageTk
# # # # # # # # import pyodbc
# # # # # # # # import ttkbootstrap as ttk
# # # # # # # # from ttkbootstrap.constants import *

# # # # # # # # # Database connection function
# # # # # # # # # def connect_db():
# # # # # # # # #     try:
# # # # # # # # #         conn = pyodbc.connect(
# # # # # # # # #             'DRIVER={ODBC Driver 17 for SQL Server};'
# # # # # # # # #             'SERVER=localhost;'  # Replace with your server name
# # # # # # # # #             'DATABASE=DigitalPrescriptionSystem;'
# # # # # # # # #             'Trusted_Connection=yes;'
# # # # # # # # #         )
# # # # # # # # def get_connection():
# # # # # # # #     return pyodbc.connect(
# # # # # # # #         'DRIVER={ODBC Driver 17 for SQL Server};'
# # # # # # # #         'SERVER=localhost;'
# # # # # # # #         'DATABASE=digital_prescription;'
# # # # # # # #         'Trusted_Connection=yes;'
# # # # # # # #     )
# # # # # # # #     #     return conn
# # # # # # # #     # except Exception as e:
# # # # # # # #     #     messagebox.showerror("Error", f"Database connection failed: {e}")
# # # # # # # #     #     return None

# # # # # # # # # Function to validate patient and doctor IDs
# # # # # # # # def validate_ids(patient_id, doctor_id):
# # # # # # # #     try:
# # # # # # # #         conn = pyodbc.connect()
# # # # # # # #         if conn:
# # # # # # # #             cursor = conn.cursor()
# # # # # # # #             cursor.execute("SELECT COUNT(*) FROM Patients WHERE patient_id = ?", (patient_id,))
# # # # # # # #             patient_exists = cursor.fetchone()[0] > 0
# # # # # # # #             cursor.execute("SELECT COUNT(*) FROM Doctors WHERE doctor_id = ?", (doctor_id,))
# # # # # # # #             doctor_exists = cursor.fetchone()[0] > 0
# # # # # # # #             cursor.close()
# # # # # # # #             conn.close()
# # # # # # # #             return patient_exists and doctor_exists
# # # # # # # #         return False
# # # # # # # #     except:
# # # # # # # #         return False

# # # # # # # # # Function to add a patient
# # # # # # # # def add_patient():
# # # # # # # #     name = patient_name_entry.get()
# # # # # # # #     age = patient_age_entry.get()
# # # # # # # #     gender = patient_gender_entry.get()
# # # # # # # #     contact = patient_contact_entry.get()

# # # # # # # #     if not name or not age or not gender or not contact:
# # # # # # # #         messagebox.showwarning("Input Error", "All fields are required!")
# # # # # # # #         return

# # # # # # # #     try:
# # # # # # # #         conn =pyodbc.connect()
# # # # # # # #         if conn:
# # # # # # # #             cursor = conn.cursor()
# # # # # # # #             cursor.execute(
# # # # # # # #                 "INSERT INTO Patients (name, age, gender, contact) VALUES (?, ?, ?, ?)",
# # # # # # # #                 (name, int(age), gender, contact)
# # # # # # # #             )
# # # # # # # #             conn.commit()
# # # # # # # #             messagebox.showinfo("Success", "Patient added successfully!")
# # # # # # # #             clear_patient_entries()
# # # # # # # #             cursor.close()
# # # # # # # #             conn.close()
# # # # # # # #     except Exception as e:
# # # # # # # #         messagebox.showerror("Error", f"Failed to add patient: {e}")

# # # # # # # # # Function to add a doctor
# # # # # # # # def add_doctor():
# # # # # # # #     name = doctor_name_entry.get()
# # # # # # # #     specialization = doctor_specialization_entry.get()
# # # # # # # #     contact = doctor_contact_entry.get()

# # # # # # # #     if not name or not specialization or not contact:
# # # # # # # #         messagebox.showwarning("Input Error", "All fields are required!")
# # # # # # # #         return

# # # # # # # #     try:
# # # # # # # #         conn = pyodbc.connect()
# # # # # # # #         if conn:
# # # # # # # #             cursor = conn.cursor()
# # # # # # # #             cursor.execute(
# # # # # # # #                 "INSERT INTO Doctors (name, specialization, contact) VALUES (?, ?, ?)",
# # # # # # # #                 (name, specialization, contact)
# # # # # # # #             )
# # # # # # # #             conn.commit()
# # # # # # # #             messagebox.showinfo("Success", "Doctor added successfully!")
# # # # # # # #             clear_doctor_entries()
# # # # # # # #             cursor.close()
# # # # # # # #             conn.close()
# # # # # # # #     except Exception as e:
# # # # # # # #         messagebox.showerror("Error", f"Failed to add doctor: {e}")

# # # # # # # # # Function to add a prescription
# # # # # # # # def add_prescription():
# # # # # # # #     patient_id = prescription_patient_id_entry.get()
# # # # # # # #     doctor_id = prescription_doctor_id_entry.get()
# # # # # # # #     medicines = prescription_medicines_entry.get()
# # # # # # # #     instructions = prescription_instructions_entry.get()

# # # # # # # #     if not patient_id or not doctor_id or not medicines:
# # # # # # # #         messagebox.showwarning("Input Error", "Required fields are missing!")
# # # # # # # #         return

# # # # # # # #     if not validate_ids(int(patient_id), int(doctor_id)):
# # # # # # # #         messagebox.showwarning("Input Error", "Invalid Patient ID or Doctor ID!")
# # # # # # # #         return

# # # # # # # #     try:
# # # # # # # #         conn = pyodbc.connect()
# # # # # # # #         if conn:
# # # # # # # #             cursor = conn.cursor()
# # # # # # # #             cursor.execute(
# # # # # # # #                 "INSERT INTO Prescriptions (patient_id, doctor_id, date, medicines, instructions) VALUES (?, ?, GETDATE(), ?, ?)",
# # # # # # # #                 (int(patient_id), int(doctor_id), medicines, instructions)
# # # # # # # #             )
# # # # # # # #             conn.commit()
# # # # # # # #             messagebox.showinfo("Success", "Prescription added successfully!")
# # # # # # # #             clear_prescription_entries()
# # # # # # # #             cursor.close()
# # # # # # # #             conn.close()
# # # # # # # #     except Exception as e:
# # # # # # # #         messagebox.showerror("Error", f"Failed to add prescription: {e}")

# # # # # # # # # Function to view prescriptions
# # # # # # # # def view_prescriptions():
# # # # # # # #     try:
# # # # # # # #         conn =pyodbc.connect()
# # # # # # # #         if conn:
# # # # # # # #             cursor = conn.cursor()
# # # # # # # #             cursor.execute("""
# # # # # # # #                 SELECT p.prescription_id, pt.name AS patient_name, d.name AS doctor_name, p.date, p.medicines, p.instructions
# # # # # # # #                 FROM Prescriptions p
# # # # # # # #                 JOIN Patients pt ON p.patient_id = pt.patient_id
# # # # # # # #                 JOIN Doctors d ON p.doctor_id = d.doctor_id
# # # # # # # #             """)
# # # # # # # #             rows = cursor.fetchall()

# # # # # # # #             # Clear previous data in treeview
# # # # # # # #             for row in tree.get_children():
# # # # # # # #                 tree.delete(row)

# # # # # # # #             # Insert data into treeview
# # # # # # # #             for row in rows:
# # # # # # # #                 tree.insert("", "end", values=row)

# # # # # # # #             cursor.close()
# # # # # # # #             conn.close()
# # # # # # # #     except Exception as e:
# # # # # # # #         messagebox.showerror("Error", f"Failed to fetch prescriptions: {e}")

# # # # # # # # # Function to search prescriptions
# # # # # # # # def search_prescriptions():
# # # # # # # #     search_term = search_entry.get().strip()
# # # # # # # #     try:
# # # # # # # #         conn = pyodbc.connect()
# # # # # # # #         if conn:
# # # # # # # #             cursor = conn.cursor()
# # # # # # # #             query = """
# # # # # # # #                 SELECT p.prescription_id, pt.name AS patient_name, d.name AS doctor_name, p.date, p.medicines, p.instructions
# # # # # # # #                 FROM Prescriptions p
# # # # # # # #                 JOIN Patients pt ON p.patient_id = pt.patient_id
# # # # # # # #                 JOIN Doctors d ON p.doctor_id = d.doctor_id
# # # # # # # #                 WHERE pt.name LIKE ? OR p.date LIKE ?
# # # # # # # #             """
# # # # # # # #             cursor.execute(query, (f'%{search_term}%', f'%{search_term}%'))
# # # # # # # #             rows = cursor.fetchall()

# # # # # # # #             # Clear previous data in treeview
# # # # # # # #             for row in tree.get_children():
# # # # # # # #                 tree.delete(row)

# # # # # # # #             # Insert data into treeview
# # # # # # # #             for row in rows:
# # # # # # # #                 tree.insert("", "end", values=row)

# # # # # # # #             cursor.close()
# # # # # # # #             conn.close()
# # # # # # # #     except Exception as e:
# # # # # # # #         messagebox.showerror("Error", f"Failed to search prescriptions: {e}")

# # # # # # # # # Function to update a prescription
# # # # # # # # def update_prescription():
# # # # # # # #     selected_item = tree.selection()
# # # # # # # #     if not selected_item:
# # # # # # # #         messagebox.showwarning("Selection Error", "Please select a prescription!")
# # # # # # # #         return

# # # # # # # #     prescription_id = tree.item(selected_item)["values"][0]

# # # # # # # #     # Create update window
# # # # # # # #     update_window = ttk.Toplevel(root)
# # # # # # # #     update_window.title("Update Prescription")
# # # # # # # #     update_window.geometry("400x300")

# # # # # # # #     ttk.Label(update_window, text="Patient ID:").grid(row=0, column=0, padx=5, pady=5)
# # # # # # # #     update_patient_id_entry = ttk.Entry(update_window)
# # # # # # # #     update_patient_id_entry.grid(row=0, column=1, padx=5, pady=5)

# # # # # # # #     ttk.Label(update_window, text="Doctor ID:").grid(row=1, column=0, padx=5, pady=5)
# # # # # # # #     update_doctor_id_entry = ttk.Entry(update_window)
# # # # # # # #     update_doctor_id_entry.grid(row=1, column=1, padx=5, pady=5)

# # # # # # # #     ttk.Label(update_window, text="Medicines:").grid(row=2, column=0, padx=5, pady=5)
# # # # # # # #     update_medicines_entry = ttk.Entry(update_window)
# # # # # # # #     update_medicines_entry.grid(row=2, column=1, padx=5, pady=5)

# # # # # # # #     ttk.Label(update_window, text="Instructions:").grid(row=3, column=0, padx=5, pady=5)
# # # # # # # #     update_instructions_entry = ttk.Entry(update_window)
# # # # # # # #     update_instructions_entry.grid(row=3, column=1, padx=5, pady=5)

# # # # # # # #     # Load existing data
# # # # # # # #     try:
# # # # # # # #         conn = pyodbc.connect()
# # # # # # # #         if conn:
# # # # # # # #             cursor = conn.cursor()
# # # # # # # #             cursor.execute("SELECT patient_id, doctor_id, medicines, instructions FROM Prescriptions WHERE prescription_id = ?", (prescription_id,))
# # # # # # # #             row = cursor.fetchone()
# # # # # # # #             update_patient_id_entry.insert(0, row[0])
# # # # # # # #             update_doctor_id_entry.insert(0, row[1])
# # # # # # # #             update_medicines_entry.insert(0, row[2])
# # # # # # # #             update_instructions_entry.insert(0, row[3] if row[3] else "")
# # # # # # # #             cursor.close()
# # # # # # # #             conn.close()
# # # # # # # #     except Exception as e:
# # # # # # # #         messagebox.showerror("Error", f"Failed to load prescription: {e}")
# # # # # # # #         update_window.destroy()
# # # # # # # #         return

# # # # # # # #     # Save updated data
# # # # # # # #     def save_update():
# # # # # # # #         patient_id = update_patient_id_entry.get()
# # # # # # # #         doctor_id = update_doctor_id_entry.get()
# # # # # # # #         medicines = update_medicines_entry.get()
# # # # # # # #         instructions = update_instructions_entry.get()

# # # # # # # #         if not patient_id or not doctor_id or not medicines:
# # # # # # # #             messagebox.showwarning("Input Error", "Required fields are missing!")
# # # # # # # #             return

# # # # # # # #         if not validate_ids(int(patient_id), int(doctor_id)):
# # # # # # # #             messagebox.showwarning("Input Error", "Invalid Patient ID or Doctor ID!")
# # # # # # # #             return

# # # # # # # #         try:
# # # # # # # #             conn = pyodbc.connect()
# # # # # # # #             if conn:
# # # # # # # #                 cursor = conn.cursor()
# # # # # # # #                 cursor.execute(
# # # # # # # #                     "UPDATE Prescriptions SET patient_id = ?, doctor_id = ?, medicines = ?, instructions = ? WHERE prescription_id = ?",
# # # # # # # #                     (int(patient_id), int(doctor_id), medicines, instructions, prescription_id)
# # # # # # # #                 )
# # # # # # # #                 conn.commit()
# # # # # # # #                 messagebox.showinfo("Success", "Prescription updated successfully!")
# # # # # # # #                 view_prescriptions()
# # # # # # # #                 update_window.destroy()
# # # # # # # #                 cursor.close()
# # # # # # # #                 conn.close()
# # # # # # # #         except Exception as e:
# # # # # # # #             messagebox.showerror("Error", f"Failed to update prescription: {e}")

# # # # # # # #     ttk.Button(update_window, text="Save", command=save_update, bootstyle=SUCCESS).grid(row=4, column=0, columnspan=2, pady=10)

# # # # # # # # # Function to delete a prescription
# # # # # # # # def delete_prescription():
# # # # # # # #     selected_item = tree.selection()
# # # # # # # #     if not selected_item:
# # # # # # # #         messagebox.showwarning("Selection Error", "Please select a prescription!")
# # # # # # # #         return
# # # # # # # #     prescription_id = tree.item(selected_item)["values"][0]
# # # # # # # #     try:
# # # # # # # #         conn = pyodbc.connect()
# # # # # # # #         if conn:
# # # # # # # #             cursor = conn.cursor()
# # # # # # # #             cursor.execute("DELETE FROM Prescriptions WHERE prescription_id = ?", (prescription_id,))
# # # # # # # #             conn.commit()
# # # # # # # #             messagebox.showinfo("Success", "Prescription deleted!")
# # # # # # # #             view_prescriptions()
# # # # # # # #             cursor.close()
# # # # # # # #             conn.close()
# # # # # # # #     except Exception as e:
# # # # # # # #         messagebox.showerror("Error", f"Failed to delete prescription: {e}")

# # # # # # # # # Clear patient entry fields
# # # # # # # # def clear_patient_entries():
# # # # # # # #     patient_name_entry.delete(0, tk.END)
# # # # # # # #     patient_age_entry.delete(0, tk.END)
# # # # # # # #     patient_gender_entry.delete(0, tk.END)
# # # # # # # #     patient_contact_entry.delete(0, tk.END)

# # # # # # # # # Clear doctor entry fields
# # # # # # # # def clear_doctor_entries():
# # # # # # # #     doctor_name_entry.delete(0, tk.END)
# # # # # # # #     doctor_specialization_entry.delete(0, tk.END)
# # # # # # # #     doctor_contact_entry.delete(0, tk.END)

# # # # # # # # # Clear prescription entry fields
# # # # # # # # def clear_prescription_entries():
# # # # # # # #     prescription_patient_id_entry.delete(0, tk.END)
# # # # # # # #     prescription_doctor_id_entry.delete(0, tk.END)
# # # # # # # #     prescription_medicines_entry.delete(0, tk.END)
# # # # # # # #     prescription_instructions_entry.delete(0, tk.END)

# # # # # # # # # Function to show main app
# # # # # # # # def show_main_app():
# # # # # # # #     welcome_window.destroy()  # Close welcome window
# # # # # # # #     global root
# # # # # # # #     root = ttk.Window(themename="flatly")
# # # # # # # #     root.title("Digital Prescription System")
# # # # # # # #     root.geometry("900x700")

# # # # # # # #     # Create a notebook (tabs)
# # # # # # # #     notebook = ttk.Notebook(root)
# # # # # # # #     notebook.pack(pady=10, fill="both", expand=True)

# # # # # # # #     # Tab 1: Add Patient
# # # # # # # #     patient_frame = ttk.Frame(notebook)
# # # # # # # #     notebook.add(patient_frame, text="Add Patient")

# # # # # # # #     ttk.Label(patient_frame, text="Name:", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10)
# # # # # # # #     global patient_name_entry
# # # # # # # #     patient_name_entry = ttk.Entry(patient_frame, width=30)
# # # # # # # #     patient_name_entry.grid(row=0, column=1, padx=10, pady=10)

# # # # # # # #     ttk.Label(patient_frame, text="Age:", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10)
# # # # # # # #     global patient_age_entry
# # # # # # # #     patient_age_entry = ttk.Entry(patient_frame, width=30)
# # # # # # # #     patient_age_entry.grid(row=1, column=1, padx=10, pady=10)

# # # # # # # #     ttk.Label(patient_frame, text="Gender:", font=("Arial", 12)).grid(row=2, column=0, padx=10, pady=10)
# # # # # # # #     global patient_gender_entry
# # # # # # # #     patient_gender_entry = ttk.Entry(patient_frame, width=30)
# # # # # # # #     patient_gender_entry.grid(row=2, column=1, padx=10, pady=10)

# # # # # # # #     ttk.Label(patient_frame, text="Contact:", font=("Arial", 12)).grid(row=3, column=0, padx=10, pady=10)
# # # # # # # #     global patient_contact_entry
# # # # # # # #     patient_contact_entry = ttk.Entry(patient_frame, width=30)
# # # # # # # #     patient_contact_entry.grid(row=3, column=1, padx=10, pady=10)

# # # # # # # #     ttk.Button(patient_frame, text="Add Patient", command=add_patient, bootstyle=SUCCESS).grid(row=4, column=0, columnspan=2, pady=20)

# # # # # # # #     # Tab 2: Add Doctor
# # # # # # # #     doctor_frame = ttk.Frame(notebook)
# # # # # # # #     notebook.add(doctor_frame, text="Add Doctor")

# # # # # # # #     ttk.Label(doctor_frame, text="Name:", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10)
# # # # # # # #     global doctor_name_entry
# # # # # # # #     doctor_name_entry = ttk.Entry(doctor_frame, width=30)
# # # # # # # #     doctor_name_entry.grid(row=0, column=1, padx=10, pady=10)

# # # # # # # #     ttk.Label(doctor_frame, text="Specialization:", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10)
# # # # # # # #     global doctor_specialization_entry
# # # # # # # #     doctor_specialization_entry = ttk.Entry(doctor_frame, width=30)
# # # # # # # #     doctor_specialization_entry.grid(row=1, column=1, padx=10, pady=10)

# # # # # # # #     ttk.Label(doctor_frame, text="Contact:", font=("Arial", 12)).grid(row=2, column=0, padx=10, pady=10)
# # # # # # # #     global doctor_contact_entry
# # # # # # # #     doctor_contact_entry = ttk.Entry(doctor_frame, width=30)
# # # # # # # #     doctor_contact_entry.grid(row=2, column=1, padx=10, pady=10)

# # # # # # # #     ttk.Button(doctor_frame, text="Add Doctor", command=add_doctor, bootstyle=SUCCESS).grid(row=3, column=0, columnspan=2, pady=20)

# # # # # # # #     # Tab 3: Add Prescription
# # # # # # # #     prescription_frame = ttk.Frame(notebook)
# # # # # # # #     notebook.add(prescription_frame, text="Add Prescription")

# # # # # # # #     ttk.Label(prescription_frame, text="Patient ID:", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10)
# # # # # # # #     global prescription_patient_id_entry
# # # # # # # #     prescription_patient_id_entry = ttk.Entry(prescription_frame, width=30)
# # # # # # # #     prescription_patient_id_entry.grid(row=0, column=1, padx=10, pady=10)

# # # # # # # #     ttk.Label(prescription_frame, text="Doctor ID:", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10)
# # # # # # # #     global prescription_doctor_id_entry
# # # # # # # #     prescription_doctor_id_entry = ttk.Entry(prescription_frame, width=30)
# # # # # # # #     prescription_doctor_id_entry.grid(row=1, column=1, padx=10, pady=10)

# # # # # # # #     ttk.Label(prescription_frame, text="Medicines:", font=("Arial", 12)).grid(row=2, column=0, padx=10, pady=10)
# # # # # # # #     global prescription_medicines_entry
# # # # # # # #     prescription_medicines_entry = ttk.Entry(prescription_frame, width=30)
# # # # # # # #     prescription_medicines_entry.grid(row=2, column=1, padx=10, pady=10)

# # # # # # # #     ttk.Label(prescription_frame, text="Instructions:", font=("Arial", 12)).grid(row=3, column=0, padx=10, pady=10)
# # # # # # # #     global prescription_instructions_entry
# # # # # # # #     prescription_instructions_entry = ttk.Entry(prescription_frame, width=30)
# # # # # # # #     prescription_instructions_entry.grid(row=3, column=1, padx=10, pady=10)

# # # # # # # #     ttk.Button(prescription_frame, text="Add Prescription", command=add_prescription, bootstyle=SUCCESS).grid(row=4, column=0, columnspan=2, pady=20)

# # # # # # # #     # Tab 4: View Prescriptions
# # # # # # # #     view_frame = ttk.Frame(notebook)
# # # # # # # #     notebook.add(view_frame, text="View Prescriptions")

# # # # # # # #     ttk.Label(view_frame, text="Search (Patient Name or Date):", font=("Arial", 12)).pack(pady=10)
# # # # # # # #     global search_entry
# # # # # # # #     search_entry = ttk.Entry(view_frame, width=40)
# # # # # # # #     search_entry.pack(pady=5)
# # # # # # # #     ttk.Button(view_frame, text="Search", command=search_prescriptions, bootstyle=INFO).pack(pady=10)

# # # # # # # #     global tree
# # # # # # # #     columns = ("ID", "Patient", "Doctor", "Date", "Medicines", "Instructions")
# # # # # # # #     tree = ttk.Treeview(view_frame, columns=columns, show="headings")
# # # # # # # #     tree.pack(fill="both", expand=True, padx=10, pady=10)

# # # # # # # #     for col in columns:
# # # # # # # #         tree.heading(col, text=col)
# # # # # # # #         tree.column(col, width=150)

# # # # # # # #     ttk.Button(view_frame, text="Refresh", command=view_prescriptions, bootstyle=PRIMARY).pack(pady=10)
# # # # # # # #     ttk.Button(view_frame, text="Update Selected", command=update_prescription, bootstyle=WARNING).pack(pady=10)
# # # # # # # #     ttk.Button(view_frame, text="Delete Selected", command=delete_prescription, bootstyle=DANGER).pack(pady=10)

# # # # # # # #     # Run the main app
# # # # # # # #     root.mainloop()

# # # # # # # # # Create welcome window
# # # # # # # # welcome_window = ttk.Window(themename="flatly")
# # # # # # # # welcome_window.title("Welcome")
# # # # # # # # welcome_window.geometry("600x400")

# # # # # # # # # Load and display image
# # # # # # # # try:
# # # # # # # #     img = Image.open("welcome_image.png").resize((200, 200), Image.LANCZOS)
# # # # # # # #     photo = ImageTk.PhotoImage(img)
# # # # # # # #     image_label = ttk.Label(welcome_window, image=photo)
# # # # # # # #     image_label.image = photo  # Keep a reference
# # # # # # # #     image_label.pack(pady=20)
# # # # # # # # except Exception as e:
# # # # # # # #     messagebox.showerror("Error", f"Failed to load image: {e}")

# # # # # # # # # Project name
# # # # # # # # ttk.Label(welcome_window, text="Digital Prescription System", font=("Arial", 20, "bold")).pack(pady=10)

# # # # # # # # # Quote
# # # # # # # # ttk.Label(welcome_window, text="\"Empowering Healthcare with Technology\"", font=("Arial", 12, "italic")).pack(pady=10)

# # # # # # # # # Start button
# # # # # # # # ttk.Button(welcome_window, text="Start", command=show_main_app, bootstyle=SUCCESS, width=20).pack(pady=20)

# # # # # # # # # Run the welcome window
# # # # # # # # welcome_window.mainloop()





# # # # # # # import tkinter as tk
# # # # # # # from tkinter import messagebox, ttk
# # # # # # # # from PIL import Image, ImageTk
# # # # # # # from tkinter import PhotoImage
# # # # # # # import pyodbc
# # # # # # # import ttkbootstrap as ttk
# # # # # # # from ttkbootstrap.constants import *

# # # # # # # # Database connection function
# # # # # # # def connect_db():
# # # # # # #     try:
# # # # # # #         conn = pyodbc.connect(
# # # # # # #             'DRIVER={SQL Server};'
# # # # # # #             'SERVER=localhost;'  # Replace with localhost\SQLEXPRESS if needed
# # # # # # #             'DATABASE=DigitalPrescriptionSystem;'
# # # # # # #             'Trusted_Connection=yes;'
# # # # # # #         )
# # # # # # #         return conn
# # # # # # #     except Exception as e:
# # # # # # #         messagebox.showerror("Error", f"Database connection failed: {e}")
# # # # # # #         return None

# # # # # # # # Function to validate patient and doctor IDs
# # # # # # # def validate_ids(patient_id, doctor_id):
# # # # # # #     try:
# # # # # # #         conn = connect_db()
# # # # # # #         if conn:
# # # # # # #             cursor = conn.cursor()
# # # # # # #             cursor.execute("SELECT COUNT(*) FROM Patients WHERE patient_id = ?", (patient_id,))
# # # # # # #             patient_exists = cursor.fetchone()[0] > 0
# # # # # # #             cursor.execute("SELECT COUNT(*) FROM Doctors WHERE doctor_id = ?", (doctor_id,))
# # # # # # #             doctor_exists = cursor.fetchone()[0] > 0
# # # # # # #             cursor.close()
# # # # # # #             conn.close()
# # # # # # #             return patient_exists and doctor_exists
# # # # # # #         return False
# # # # # # #     except:
# # # # # # #         return False

# # # # # # # # Function to add a patient
# # # # # # # def add_patient():
# # # # # # #     name = patient_name_entry.get()
# # # # # # #     age = patient_age_entry.get()
# # # # # # #     gender = patient_gender_entry.get()
# # # # # # #     contact = patient_contact_entry.get()

# # # # # # #     if not name or not age or not gender or not contact:
# # # # # # #         messagebox.showwarning("Input Error", "All fields are required!")
# # # # # # #         return

# # # # # # #     try:
# # # # # # #         conn = connect_db()
# # # # # # #         if conn:
# # # # # # #             cursor = conn.cursor()
# # # # # # #             cursor.execute(
# # # # # # #                 "INSERT INTO Patients (name, age, gender, contact) VALUES (?, ?, ?, ?)",
# # # # # # #                 (name, int(age), gender, contact)
# # # # # # #             )
# # # # # # #             conn.commit()
# # # # # # #             messagebox.showinfo("Success", "Patient added successfully!")
# # # # # # #             clear_patient_entries()
# # # # # # #             cursor.close()
# # # # # # #             conn.close()
# # # # # # #     except Exception as e:
# # # # # # #         messagebox.showerror("Error", f"Failed to add patient: {e}")

# # # # # # # # Function to add a doctor
# # # # # # # def add_doctor():
# # # # # # #     name = doctor_name_entry.get()
# # # # # # #     specialization = doctor_specialization_entry.get()
# # # # # # #     contact = doctor_contact_entry.get()

# # # # # # #     if not name or not specialization or not contact:
# # # # # # #         messagebox.showwarning("Input Error", "All fields are required!")
# # # # # # #         return

# # # # # # #     try:
# # # # # # #         conn = connect_db()
# # # # # # #         if conn:
# # # # # # #             cursor = conn.cursor()
# # # # # # #             cursor.execute(
# # # # # # #                 "INSERT INTO Doctors (name, specialization, contact) VALUES (?, ?, ?)",
# # # # # # #                 (name, specialization, contact)
# # # # # # #             )
# # # # # # #             conn.commit()
# # # # # # #             messagebox.showinfo("Success", "Doctor added successfully!")
# # # # # # #             clear_doctor_entries()
# # # # # # #             cursor.close()
# # # # # # #             conn.close()
# # # # # # #     except Exception as e:
# # # # # # #         messagebox.showerror("Error", f"Failed to add doctor: {e}")

# # # # # # # # Function to add a prescription
# # # # # # # def add_prescription():
# # # # # # #     patient_id = prescription_patient_id_entry.get()
# # # # # # #     doctor_id = prescription_doctor_id_entry.get()
# # # # # # #     medicines = prescription_medicines_entry.get()
# # # # # # #     instructions = prescription_instructions_entry.get()

# # # # # # #     if not patient_id or not doctor_id or not medicines:
# # # # # # #         messagebox.showwarning("Input Error", "Required fields are missing!")
# # # # # # #         return

# # # # # # #     if not validate_ids(int(patient_id), int(doctor_id)):
# # # # # # #         messagebox.showwarning("Input Error", "Invalid Patient ID or Doctor ID!")
# # # # # # #         return

# # # # # # #     try:
# # # # # # #         conn = connect_db()
# # # # # # #         if conn:
# # # # # # #             cursor = conn.cursor()
# # # # # # #             cursor.execute(
# # # # # # #                 "INSERT INTO Prescriptions (patient_id, doctor_id, date, medicines, instructions) VALUES (?, ?, GETDATE(), ?, ?)",
# # # # # # #                 (int(patient_id), int(doctor_id), medicines, instructions)
# # # # # # #             )
# # # # # # #             conn.commit()
# # # # # # #             messagebox.showinfo("Success", "Prescription added successfully!")
# # # # # # #             clear_prescription_entries()
# # # # # # #             cursor.close()
# # # # # # #             conn.close()
# # # # # # #     except Exception as e:
# # # # # # #         messagebox.showerror("Error", f"Failed to add prescription: {e}")

# # # # # # # # Function to view prescriptions
# # # # # # # def view_prescriptions():
# # # # # # #     try:
# # # # # # #         conn = connect_db()
# # # # # # #         if conn:
# # # # # # #             cursor = conn.cursor()
# # # # # # #             cursor.execute("""
# # # # # # #                 SELECT p.prescription_id, pt.name AS patient_name, d.name AS doctor_name, p.date, p.medicines, p.instructions
# # # # # # #                 FROM Prescriptions p
# # # # # # #                 JOIN Patients pt ON p.patient_id = pt.patient_id
# # # # # # #                 JOIN Doctors d ON p.doctor_id = d.doctor_id
# # # # # # #             """)
# # # # # # #             rows = cursor.fetchall()

# # # # # # #             # Clear previous data in treeview
# # # # # # #             for row in tree.get_children():
# # # # # # #                 tree.delete(row)

# # # # # # #             # Insert data into treeview
# # # # # # #             for row in rows:
# # # # # # #                 tree.insert("", "end", values=row)

# # # # # # #             cursor.close()
# # # # # # #             conn.close()
# # # # # # #     except Exception as e:
# # # # # # #         messagebox.showerror("Error", f"Failed to fetch prescriptions: {e}")

# # # # # # # # Function to search prescriptions
# # # # # # # def search_prescriptions():
# # # # # # #     search_term = search_entry.get().strip()
# # # # # # #     try:
# # # # # # #         conn = connect_db()
# # # # # # #         if conn:
# # # # # # #             cursor = conn.cursor()
# # # # # # #             query = """
# # # # # # #                 SELECT p.prescription_id, pt.name AS patient_name, d.name AS doctor_name, p.date, p.medicines, p.instructions
# # # # # # #                 FROM Prescriptions p
# # # # # # #                 JOIN Patients pt ON p.patient_id = pt.patient_id
# # # # # # #                 JOIN Doctors d ON p.doctor_id = d.doctor_id
# # # # # # #                 WHERE pt.name LIKE ? OR p.date LIKE ?
# # # # # # #             """
# # # # # # #             cursor.execute(query, (f'%{search_term}%', f'%{search_term}%'))
# # # # # # #             rows = cursor.fetchall()

# # # # # # #             # Clear previous data in treeview
# # # # # # #             for row in tree.get_children():
# # # # # # #                 tree.delete(row)

# # # # # # #             # Insert data into treeview
# # # # # # #             for row in rows:
# # # # # # #                 tree.insert("", "end", values=row)

# # # # # # #             cursor.close()
# # # # # # #             conn.close()
# # # # # # #     except Exception as e:
# # # # # # #         messagebox.showerror("Error", f"Failed to search prescriptions: {e}")

# # # # # # # # Function to update a prescription
# # # # # # # def update_prescription():
# # # # # # #     selected_item = tree.selection()
# # # # # # #     if not selected_item:
# # # # # # #         messagebox.showwarning("Selection Error", "Please select a prescription!")
# # # # # # #         return

# # # # # # #     prescription_id = tree.item(selected_item)["values"][0]

# # # # # # #     # Create update window
# # # # # # #     update_window = ttk.Toplevel(root)
# # # # # # #     update_window.title("Update Prescription")
# # # # # # #     update_window.geometry("400x300")
# # # # # # #     update_window.configure(bg="#f0f4f8")

# # # # # # #     ttk.Label(update_window, text="Patient ID:", font=("Arial", 12), background="#f0f4f8").grid(row=0, column=0, padx=10, pady=10)
# # # # # # #     update_patient_id_entry = ttk.Entry(update_window)
# # # # # # #     update_patient_id_entry.grid(row=0, column=1, padx=10, pady=10)

# # # # # # #     ttk.Label(update_window, text="Doctor ID:", font=("Arial", 12), background="#f0f4f8").grid(row=1, column=0, padx=10, pady=10)
# # # # # # #     update_doctor_id_entry = ttk.Entry(update_window)
# # # # # # #     update_doctor_id_entry.grid(row=1, column=1, padx=10, pady=10)

# # # # # # #     ttk.Label(update_window, text="Medicines:", font=("Arial", 12), background="#f0f4f8").grid(row=2, column=0, padx=10, pady=10)
# # # # # # #     update_medicines_entry = ttk.Entry(update_window)
# # # # # # #     update_medicines_entry.grid(row=2, column=1, padx=10, pady=10)

# # # # # # #     ttk.Label(update_window, text="Instructions:", font=("Arial", 12), background="#f0f4f8").grid(row=3, column=0, padx=10, pady=10)
# # # # # # #     update_instructions_entry = ttk.Entry(update_window)
# # # # # # #     update_instructions_entry.grid(row=3, column=1, padx=10, pady=10)

# # # # # # #     # Load existing data
# # # # # # #     try:
# # # # # # #         conn = connect_db()
# # # # # # #         if conn:
# # # # # # #             cursor = conn.cursor()
# # # # # # #             cursor.execute("SELECT patient_id, doctor_id, medicines, instructions FROM Prescriptions WHERE prescription_id = ?", (prescription_id,))
# # # # # # #             row = cursor.fetchone()
# # # # # # #             update_patient_id_entry.insert(0, row[0])
# # # # # # #             update_doctor_id_entry.insert(0, row[1])
# # # # # # #             update_medicines_entry.insert(0, row[2])
# # # # # # #             update_instructions_entry.insert(0, row[3] if row[3] else "")
# # # # # # #             cursor.close()
# # # # # # #             conn.close()
# # # # # # #     except Exception as e:
# # # # # # #         messagebox.showerror("Error", f"Failed to load prescription: {e}")
# # # # # # #         update_window.destroy()
# # # # # # #         return

# # # # # # #     # Save updated data
# # # # # # #     def save_update():
# # # # # # #         patient_id = update_patient_id_entry.get()
# # # # # # #         doctor_id = update_doctor_id_entry.get()
# # # # # # #         medicines = update_medicines_entry.get()
# # # # # # #         instructions = update_instructions_entry.get()

# # # # # # #         if not patient_id or not doctor_id or not medicines:
# # # # # # #             messagebox.showwarning("Input Error", "Required fields are missing!")
# # # # # # #             return

# # # # # # #         if not validate_ids(int(patient_id), int(doctor_id)):
# # # # # # #             messagebox.showwarning("Input Error", "Invalid Patient ID or Doctor ID!")
# # # # # # #             return

# # # # # # #         try:
# # # # # # #             conn = connect_db()
# # # # # # #             if conn:
# # # # # # #                 cursor = conn.cursor()
# # # # # # #                 cursor.execute(
# # # # # # #                     "UPDATE Prescriptions SET patient_id = ?, doctor_id = ?, medicines = ?, instructions = ? WHERE prescription_id = ?",
# # # # # # #                     (int(patient_id), int(doctor_id), medicines, instructions, prescription_id)
# # # # # # #                 )
# # # # # # #                 conn.commit()
# # # # # # #                 messagebox.showinfo("Success", "Prescription updated successfully!")
# # # # # # #                 view_prescriptions()
# # # # # # #                 update_window.destroy()
# # # # # # #                 cursor.close()
# # # # # # #                 conn.close()
# # # # # # #         except Exception as e:
# # # # # # #             messagebox.showerror("Error", f"Failed to update prescription: {e}")

# # # # # # #     ttk.Button(update_window, text="Save", command=save_update, bootstyle=SUCCESS).grid(row=4, column=0, columnspan=2, pady=20)

# # # # # # # # Function to delete a prescription
# # # # # # # def delete_prescription():
# # # # # # #     selected_item = tree.selection()
# # # # # # #     if not selected_item:
# # # # # # #         messagebox.showwarning("Selection Error", "Please select a prescription!")
# # # # # # #         return
# # # # # # #     prescription_id = tree.item(selected_item)["values"][0]
# # # # # # #     try:
# # # # # # #         conn = connect_db()
# # # # # # #         if conn:
# # # # # # #             cursor = conn.cursor()
# # # # # # #             cursor.execute("DELETE FROM Prescriptions WHERE prescription_id = ?", (prescription_id,))
# # # # # # #             conn.commit()
# # # # # # #             messagebox.showinfo("Success", "Prescription deleted!")
# # # # # # #             view_prescriptions()
# # # # # # #             cursor.close()
# # # # # # #             conn.close()
# # # # # # #     except Exception as e:
# # # # # # #         messagebox.showerror("Error", f"Failed to delete prescription: {e}")

# # # # # # # # Clear patient entry fields
# # # # # # # def clear_patient_entries():
# # # # # # #     patient_name_entry.delete(0, tk.END)
# # # # # # #     patient_age_entry.delete(0, tk.END)
# # # # # # #     patient_gender_entry.delete(0, tk.END)
# # # # # # #     patient_contact_entry.delete(0, tk.END)

# # # # # # # # Clear doctor entry fields
# # # # # # # def clear_doctor_entries():
# # # # # # #     doctor_name_entry.delete(0, tk.END)
# # # # # # #     doctor_specialization_entry.delete(0, tk.END)
# # # # # # #     doctor_contact_entry.delete(0, tk.END)

# # # # # # # # Clear prescription entry fields
# # # # # # # def clear_prescription_entries():
# # # # # # #     prescription_patient_id_entry.delete(0, tk.END)
# # # # # # #     prescription_doctor_id_entry.delete(0, tk.END)
# # # # # # #     prescription_medicines_entry.delete(0, tk.END)
# # # # # # #     prescription_instructions_entry.delete(0, tk.END)

# # # # # # # # Function to show main app
# # # # # # # def show_main_app():
# # # # # # #     welcome_window.destroy()  # Close welcome window
# # # # # # #     global root
# # # # # # #     root = ttk.Window(themename="superhero")  # Modern dark theme
# # # # # # #     root.title("Digital Prescription System")
# # # # # # #     root.geometry("1000x700")  # Larger window for better layout

# # # # # # #     # Add a logo in the main app
# # # # # # #     try:
# # # # # # #         img = Image.open("welcome_image.png").resize((100, 100), Image.LANCZOS)
# # # # # # #         photo = ImageTk.PhotoImage(img)
# # # # # # #         logo_label = ttk.Label(root, image=photo, background="#212529")
# # # # # # #         logo_label.image = photo
# # # # # # #         logo_label.pack(pady=10)
# # # # # # #     except Exception as e:
# # # # # # #         messagebox.showerror("Error", f"Failed to load logo: {e}")

# # # # # # #     # Create a notebook (tabs)
# # # # # # #     notebook = ttk.Notebook(root, bootstyle=PRIMARY)
# # # # # # #     notebook.pack(pady=20, padx=20, fill="both", expand=True)

# # # # # # #     # Tab 1: Add Patient
# # # # # # #     patient_frame = ttk.Frame(notebook, padding=20)
# # # # # # #     notebook.add(patient_frame, text="Add Patient")

# # # # # # #     # Center-align elements using a frame
# # # # # # #     patient_inner_frame = ttk.Frame(patient_frame)
# # # # # # #     patient_inner_frame.place(relx=0.5, rely=0.5, anchor="center")

# # # # # # #     ttk.Label(patient_inner_frame, text="Name:", font=("Arial", 12, "bold")).grid(row=0, column=0, padx=10, pady=10, sticky="e")
# # # # # # #     global patient_name_entry
# # # # # # #     patient_name_entry = ttk.Entry(patient_inner_frame, width=30, bootstyle=INFO)
# # # # # # #     patient_name_entry.grid(row=0, column=1, padx=10, pady=10)

# # # # # # #     ttk.Label(patient_inner_frame, text="Age:", font=("Arial", 12, "bold")).grid(row=1, column=0, padx=10, pady=10, sticky="e")
# # # # # # #     global patient_age_entry
# # # # # # #     patient_age_entry = ttk.Entry(patient_inner_frame, width=30, bootstyle=INFO)
# # # # # # #     patient_age_entry.grid(row=1, column=1, padx=10, pady=10)

# # # # # # #     ttk.Label(patient_inner_frame, text="Gender:", font=("Arial", 12, "bold")).grid(row=2, column=0, padx=10, pady=10, sticky="e")
# # # # # # #     global patient_gender_entry
# # # # # # #     patient_gender_entry = ttk.Entry(patient_inner_frame, width=30, bootstyle=INFO)
# # # # # # #     patient_gender_entry.grid(row=2, column=1, padx=10, pady=10)

# # # # # # #     ttk.Label(patient_inner_frame, text="Contact:", font=("Arial", 12, "bold")).grid(row=3, column=0, padx=10, pady=10, sticky="e")
# # # # # # #     global patient_contact_entry
# # # # # # #     patient_contact_entry = ttk.Entry(patient_inner_frame, width=30, bootstyle=INFO)
# # # # # # #     patient_contact_entry.grid(row=3, column=1, padx=10, pady=10)

# # # # # # #     ttk.Button(patient_inner_frame, text="Add Patient", command=add_patient, bootstyle=SUCCESS, width=20).grid(row=4, column=0, columnspan=2, pady=20)

# # # # # # #     # Tab 2: Add Doctor
# # # # # # #     doctor_frame = ttk.Frame(notebook, padding=20)
# # # # # # #     notebook.add(doctor_frame, text="Add Doctor")

# # # # # # #     doctor_inner_frame = ttk.Frame(doctor_frame)
# # # # # # #     doctor_inner_frame.place(relx=0.5, rely=0.5, anchor="center")

# # # # # # #     ttk.Label(doctor_inner_frame, text="Name:", font=("Arial", 12, "bold")).grid(row=0, column=0, padx=10, pady=10, sticky="e")
# # # # # # #     global doctor_name_entry
# # # # # # #     doctor_name_entry = ttk.Entry(doctor_inner_frame, width=30, bootstyle=INFO)
# # # # # # #     doctor_name_entry.grid(row=0, column=1, padx=10, pady=10)

# # # # # # #     ttk.Label(doctor_inner_frame, text="Specialization:", font=("Arial", 12, "bold")).grid(row=1, column=0, padx=10, pady=10, sticky="e")
# # # # # # #     global doctor_specialization_entry
# # # # # # #     doctor_specialization_entry = ttk.Entry(doctor_inner_frame, width=30, bootstyle=INFO)
# # # # # # #     doctor_specialization_entry.grid(row=1, column=1, padx=10, pady=10)

# # # # # # #     ttk.Label(doctor_inner_frame, text="Contact:", font=("Arial", 12, "bold")).grid(row=2, column=0, padx=10, pady=10, sticky="e")
# # # # # # #     global doctor_contact_entry
# # # # # # #     doctor_contact_entry = ttk.Entry(doctor_inner_frame, width=30, bootstyle=INFO)
# # # # # # #     doctor_contact_entry.grid(row=2, column=1, padx=10, pady=10)

# # # # # # #     ttk.Button(doctor_inner_frame, text="Add Doctor", command=add_doctor, bootstyle=SUCCESS, width=20).grid(row=3, column=0, columnspan=2, pady=20)

# # # # # # #     # Tab 3: Add Prescription
# # # # # # #     prescription_frame = ttk.Frame(notebook, padding=20)
# # # # # # #     notebook.add(prescription_frame, text="Add Prescription")

# # # # # # #     prescription_inner_frame = ttk.Frame(prescription_frame)
# # # # # # #     prescription_inner_frame.place(relx=0.5, rely=0.5, anchor="center")

# # # # # # #     ttk.Label(prescription_inner_frame, text="Patient ID:", font=("Arial", 12, "bold")).grid(row=0, column=0, padx=10, pady=10, sticky="e")
# # # # # # #     global prescription_patient_id_entry
# # # # # # #     prescription_patient_id_entry = ttk.Entry(prescription_inner_frame, width=30, bootstyle=INFO)
# # # # # # #     prescription_patient_id_entry.grid(row=0, column=1, padx=10, pady=10)

# # # # # # #     ttk.Label(prescription_inner_frame, text="Doctor ID:", font=("Arial", 12, "bold")).grid(row=1, column=0, padx=10, pady=10, sticky="e")
# # # # # # #     global prescription_doctor_id_entry
# # # # # # #     prescription_doctor_id_entry = ttk.Entry(prescription_inner_frame, width=30, bootstyle=INFO)
# # # # # # #     prescription_doctor_id_entry.grid(row=1, column=1, padx=10, pady=10)

# # # # # # #     ttk.Label(prescription_inner_frame, text="Medicines:", font=("Arial", 12, "bold")).grid(row=2, column=0, padx=10, pady=10, sticky="e")
# # # # # # #     global prescription_medicines_entry
# # # # # # #     prescription_medicines_entry = ttk.Entry(prescription_inner_frame, width=30, bootstyle=INFO)
# # # # # # #     prescription_medicines_entry.grid(row=2, column=1, padx=10, pady=10)

# # # # # # #     ttk.Label(prescription_inner_frame, text="Instructions:", font=("Arial", 12, "bold")).grid(row=3, column=0, padx=10, pady=10, sticky="e")
# # # # # # #     global prescription_instructions_entry
# # # # # # #     prescription_instructions_entry = ttk.Entry(prescription_inner_frame, width=30, bootstyle=INFO)
# # # # # # #     prescription_instructions_entry.grid(row=3, column=1, padx=10, pady=10)

# # # # # # #     ttk.Button(prescription_inner_frame, text="Add Prescription", command=add_prescription, bootstyle=SUCCESS, width=20).grid(row=4, column=0, columnspan=2, pady=20)

# # # # # # #     # Tab 4: View Prescriptions
# # # # # # #     view_frame = ttk.Frame(notebook, padding=20)
# # # # # # #     notebook.add(view_frame, text="View Prescriptions")

# # # # # # #     # Search bar
# # # # # # #     search_frame = ttk.Frame(view_frame)
# # # # # # #     search_frame.pack(pady=10)
# # # # # # #     ttk.Label(search_frame, text="Search (Patient Name or Date):", font=("Arial", 12, "bold")).pack(side="left", padx=10)
# # # # # # #     global search_entry
# # # # # # #     search_entry = ttk.Entry(search_frame, width=40, bootstyle=INFO)
# # # # # # #     search_entry.pack(side="left", padx=10)
# # # # # # #     ttk.Button(search_frame, text="Search", command=search_prescriptions, bootstyle=INFO, width=15).pack(side="left", padx=10)

# # # # # # #     # Treeview for prescriptions
# # # # # # #     global tree
# # # # # # #     columns = ("ID", "Patient", "Doctor", "Date", "Medicines", "Instructions")
# # # # # # #     tree = ttk.Treeview(view_frame, columns=columns, show="headings", bootstyle=PRIMARY)
# # # # # # #     tree.pack(fill="both", expand=True, padx=10, pady=10)

# # # # # # #     for col in columns:
# # # # # # #         tree.heading(col, text=col)
# # # # # # #         tree.column(col, width=150)

# # # # # # #     # Buttons
# # # # # # #     button_frame = ttk.Frame(view_frame)
# # # # # # #     button_frame.pack(pady=10)
# # # # # # #     ttk.Button(button_frame, text="Refresh", command=view_prescriptions, bootstyle=PRIMARY, width=15).pack(side="left", padx=10)
# # # # # # #     ttk.Button(button_frame, text="Update Selected", command=update_prescription, bootstyle=WARNING, width=15).pack(side="left", padx=10)
# # # # # # #     ttk.Button(button_frame, text="Delete Selected", command=delete_prescription, bootstyle=DANGER, width=15).pack(side="left", padx=10)

# # # # # # #     # Run the main app
# # # # # # #     root.mainloop()

# # # # # # # # Create welcome window
# # # # # # # welcome_window = ttk.Window(themename="superhero")
# # # # # # # welcome_window.title("Welcome")
# # # # # # # welcome_window.geometry("600x400")

# # # # # # # # Main frame to center-align everything
# # # # # # # welcome_frame = ttk.Frame(welcome_window, padding=20)
# # # # # # # welcome_frame.pack(expand=True)

# # # # # # # # Load and display image
# # # # # # # # try:
# # # # # # # #     img = Image.open(file=r"C:\Users\i.tech computers\Downloads\doctor.png").resize((200, 200), Image.LANCZOS)
# # # # # # # #     photo = ImageTk.PhotoImage(img)
# # # # # # # #     image_label = ttk.Label(welcome_frame, image=photo, background="#212529")
# # # # # # # #     image_label.image = photo
# # # # # # # #     image_label.pack(pady=20)
# # # # # # # # except Exception as e:
# # # # # # # #     messagebox.showerror("Error", f"Failed to load image: {e}")


# # # # # # # root.title("My App")
# # # # # # # root.geometry("750x750")
# # # # # # # image_path=PhotoImage(file=r"C:\Users\i.tech computers\Downloads\png-transparent-medical-service-background-smartphone-clinic-elements-thumbnail.png")
# # # # # # # bg_image=tkinter.Label(root,image=image_path)
# # # # # # # bg_image.pack()


# # # # # # # start_button = tb.Button(frame, text="Start", bootstyle="success", command=open_next_screen, width=20)
# # # # # # # start_button.pack(pady=30)


# # # # # # # # Project name
# # # # # # # ttk.Label(welcome_frame, text="Digital Prescription System", font=("jokerman", 40, "bold"), foreground="#ffffff", background="#212529").pack(pady=10)

# # # # # # # # Quote
# # # # # # # ttk.Label(welcome_frame, text="\"Empowering Healthcare with Technology\"", font=("Arial", 20, "italic"), foreground="#adb5bd", background="#212529").pack(pady=10)

# # # # # # # # Start button
# # # # # # # ttk.Button(welcome_frame, text="Start", command=show_main_app, bootstyle=SUCCESS, width=20).pack(pady=20)

# # # # # # # # Run the welcome window
# # # # # # # welcome_window.mainloop()



# # # # import customtkinter as ctk
# # # # from tkinter import messagebox, ttk
# # # # import pyodbc
# # # # from datetime import datetime

# # # # # Step 1: Database Handler Class
# # # # # Purpose: Manages all database operations (connect, query, insert, etc.)
# # # # # Why: Keeps database code separate, reusable, and maintainable
# # # # class DatabaseHandler:
# # # #     def __init__(self):
# # # #         self.conn_str = (
# # # #             "DRIVER={ODBC Driver 17 for SQL Server};"
# # # #             "SERVER=localhost;"  # Replace with your server name
# # # #             "DATABASE=PrescriptionSystem;"
# # # #             "Trusted_Connection=yes;"  # Windows Authentication
# # # #             # For SQL Authentication: "UID=sa;PWD=your_password;"
# # # #         )

# # # #     def connect(self):
# # # #         """Connect to SQL Server and return connection and cursor."""
# # # #         try:
# # # #             conn = pyodbc.connect(self.conn_str)
# # # #             return conn, conn.cursor()
# # # #         except pyodbc.Error as e:
# # # #             messagebox.showerror("Database Error", f"Connection failed: {e}")
# # # #             return None, None

# # # #     def authenticate_doctor(self, username, password):
# # # #         """Check if doctor credentials are valid. Return DoctorID if valid."""
# # # #         conn, cursor = self.connect()
# # # #         if not conn:
# # # #             return None
# # # #         try:
# # # #             cursor.execute(
# # # #                 "SELECT DoctorID FROM Doctors WHERE Username =? AND Password = ?",
# # # #                 (username, password)
# # # #             )
# # # #             result = cursor.fetchone()
# # # #             conn.close()
# # # #             return result[0] if result else None
# # # #         except pyodbc.Error as e:
# # # #             messagebox.showerror("Database Error", f"Login error: {e}")
# # # #             conn.close()
# # # #             return None

# # # #     def add_patient(self, name, age, gender, contact, medical_history):
# # # #         """Insert a new patient into the Patients table."""
# # # #         conn, cursor = self.connect()
# # # #         if not conn:
# # # #             return False
# # # #         try:
# # # #             cursor.execute(
# # # #                 """
# # # #                 INSERT INTO Patients (Name, Age, Gender, Contact, MedicalHistory)
# # # #                 VALUES (?, ?, ?, ?, ?)
# # # #                 """,
# # # #                 (name, age, gender, contact, medical_history)
# # # #             )
# # # #             conn.commit()
# # # #             conn.close()
# # # #             return True
# # # #         except pyodbc.Error as e:
# # # #             messagebox.showerror("Database Error", f"Error adding patient: {e}")
# # # #             conn.close()
# # # #             return False

# # # #     def add_prescription(self, patient_id, doctor_id, medicines, instructions):
# # # #         """Insert a new prescription into the Prescriptions table."""
# # # #         conn, cursor = self.connect()
# # # #         if not conn:
# # # #             return False
# # # #         try:
# # # #             # Verify patient exists
# # # #             cursor.execute("SELECT PatientID FROM Patients WHERE PatientID = ?", (patient_id,))
# # # #             if not cursor.fetchone():
# # # #                 messagebox.showerror("Error", "Patient not found")
# # # #                 conn.close()
# # # #                 return False
# # # #             date = datetime.now().strftime("%Y-%m-%d")
# # # #             cursor.execute(
# # # #                 """
# # # #                 INSERT INTO Prescriptions (PatientID, DoctorID, PrescriptionDate, Medicines, Instructions)
# # # #                 VALUES (?, ?, ?, ?, ?)
# # # #                 """,
# # # #                 (patient_id, doctor_id, date, medicines, instructions)
# # # #             )
# # # #             conn.commit()
# # # #             conn.close()
# # # #             return True
# # # #         except pyodbc.Error as e:
# # # #             messagebox.showerror("Database Error", f"Error adding prescription: {e}")
# # # #             conn.close()
# # # #             return False

# # # #     def get_patients(self):
# # # #         """Retrieve all patients for display."""
# # # #         conn, cursor = self.connect()
# # # #         if not conn:
# # # #             return []
# # # #         try:
# # # #             cursor.execute("SELECT PatientID, Name, Age, Gender, Contact FROM Patients")
# # # #             patients = cursor.fetchall()
# # # #             conn.close()
# # # #             return patients
# # # #         except pyodbc.Error as e:
# # # #             messagebox.showerror("Database Error", f"Error fetching patients: {e}")
# # # #             conn.close()
# # # #             return []

# # # # # Step 2: Main Application Class
# # # # # Purpose: Controls the application flow and GUI navigation
# # # # # Why: Central hub to manage screens and user interactions
# # # # class PrescriptionApp:
# # # #     def __init__(self, root):
# # # #         self.root = root
# # # #         self.root.title("Digital Prescription System")
# # # #         self.root.geometry("800x600")
# # # #         ctk.set_appearance_mode("light")  # Modern light theme
# # # #         ctk.set_default_color_theme("blue")  # Blue accents

# # # #         self.db = DatabaseHandler()  # Database handler instance
# # # #         self.current_doctor = None  # Track logged-in doctor

# # # #         # Show login screen
# # # #         self.show_login_screen()

# # # #     def clear_screen(self):
# # # #         """Remove all widgets from the root window."""
# # # #         for widget in self.root.winfo_children():
# # # #             widget.destroy()

# # # #     def show_login_screen(self):
# # # #         """Display the login screen."""
# # # #         self.clear_screen()
# # # #         LoginScreen(self)

# # # #     def show_dashboard(self):
# # # #         """Display the dashboard screen."""
# # # #         self.clear_screen()
# # # #         DashboardScreen(self)

# # # #     def show_add_patient(self):
# # # #         """Display the add patient screen."""
# # # #         self.clear_screen()
# # # #         AddPatientScreen(self)

# # # #     def show_add_prescription(self):
# # # #         """Display the add prescription screen."""
# # # #         self.clear_screen()
# # # #         AddPrescriptionScreen(self)

# # # #     def show_view_patients(self):
# # # #         """Display the view patients screen."""
# # # #         self.clear_screen()
# # # #         ViewPatientsScreen(self)

# # # # # Step 3: Login Screen Class
# # # # # Purpose: Handles doctor login with username and password
# # # # # Why: Secure entry point to the application
# # # # class LoginScreen:
# # # #     def __init__(self, app):
# # # #         self.app = app
# # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#EDF2F4")
# # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

# # # #         # Title
# # # #         ctk.CTkLabel(
# # # #             self.frame,
# # # #             text="Digital Prescription System",
# # # #             font=("Roboto", 28, "bold"),
# # # #             text_color="#2B2D42"
# # # #         ).pack(pady=30)

# # # #         # Username
# # # #         ctk.CTkLabel(self.frame, text="Username:", font=(" Roboto", 14)).pack(pady=5)
# # # #         self.username_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 14))
# # # #         self.username_entry.pack(pady=5)

# # # #         # Password
# # # #         ctk.CTkLabel(self.frame, text="Password:", font=("Roboto", 14)).pack(pady=5)
# # # #         self.password_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 14), show="*")
# # # #         self.password_entry.pack(pady=5)

# # # #         # Login Button
# # # #         ctk.CTkButton(
# # # #             self.frame,
# # # #             text="Login",
# # # #             fg_color="#3498DB",
# # # #             hover_color="#2980B9",
# # # #             font=("Roboto", 14, "bold"),
# # # #             command=self.login
# # # #         ).pack(pady=20)

# # # #     def login(self):
# # # #         """Validate login credentials and navigate to dashboard."""
# # # #         username = self.username_entry.get()
# # # #         password = self.password_entry.get()
# # # #         if not username or not password:
# # # #             messagebox.showerror("Error", "Please enter username and password")
# # # #             return
# # # #         doctor_id = self.app.db.authenticate_doctor(username, password)
# # # #         if doctor_id:
# # # #             self.app.current_doctor = doctor_id
# # # #             self.app.show_dashboard()
# # # #         else:
# # # #             messagebox.showerror("Error", "Invalid username or password")

# # # # # Step 4: Dashboard Screen Class
# # # # # Purpose: Provides navigation to other features
# # # # # Why: Central hub for user actions
# # # # class DashboardScreen:
# # # #     def __init__(self, app):
# # # #         self.app = app
# # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#EDF2F4")
# # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

# # # #         # Welcome Message
# # # #         ctk.CTkLabel(
# # # #             self.frame,
# # # #             text="Welcome, Doctor!",
# # # #             font=("Roboto", 24, "bold"),
# # # #             text_color="#2B2D42"
# # # #         ).pack(pady=30)

# # # #         # Buttons
# # # #         ctk.CTkButton(
# # # #             self.frame,
# # # #             text="Add Patient",
# # # #             fg_color="#3498DB",
# # # #             hover_color="#2980B9",
# # # #             font=("Roboto", 14, "bold"),
# # # #             command=self.app.show_add_patient
# # # #         ).pack(pady=10)
# # # #         ctk.CTkButton(
# # # #             self.frame,
# # # #             text="Add Prescription",
# # # #             fg_color="#3498DB",
# # # #             hover_color="#2980B9",
# # # #             font=("Roboto", 14, "bold"),
# # # #             command=self.app.show_add_prescription
# # # #         ).pack(pady=10)
# # # #         ctk.CTkButton(
# # # #             self.frame,
# # # #             text="View Patients",
# # # #             fg_color="#3498DB",
# # # #             hover_color="#2980B9",
# # # #             font=("Roboto", 14, "bold"),
# # # #             command=self.app.show_view_patients
# # # #         ).pack(pady=10)
# # # #         ctk.CTkButton(
# # # #             self.frame,
# # # #             text="Logout",
# # # #             fg_color="#E74C3C",
# # # #             hover_color="#C0392B",
# # # #             font=("Roboto", 14, "bold"),
# # # #             command=self.app.show_login_screen
# # # #         ).pack(pady=10)

# # # # # Step 5: Add Patient Screen Class
# # # # # Purpose: Allows adding a new patient to the database
# # # # # Why: Core feature for patient management
# # # # class AddPatientScreen:
# # # #     def __init__(self, app):
# # # #         self.app = app
# # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#EDF2F4")
# # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

# # # #         # Title
# # # #         ctk.CTkLabel(
# # # #             self.frame,
# # # #             text="Add New Patient",
# # # #             font=("Roboto", 20, "bold"),
# # # #             text_color="#2B2D42"
# # # #         ).pack(pady=20)

# # # #         # Form Fields
# # # #         ctk.CTkLabel(self.frame, text="Name:", font=("Roboto", 14)).pack(pady=5)
# # # #         self.name_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 14))
# # # #         self.name_entry.pack(pady=5)

# # # #         ctk.CTkLabel(self.frame, text="Age:", font=("Roboto", 14)).pack(pady=5)
# # # #         self.age_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 14))
# # # #         self.age_entry.pack(pady=5)

# # # #         ctk.CTkLabel(self.frame, text="Gender:", font=("Roboto", 14)).pack(pady=5)
# # # #         self.gender_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 14))
# # # #         self.gender_entry.pack(pady=5)

# # # #         ctk.CTkLabel(self.frame, text="Contact:", font=("Roboto", 14)).pack(pady=5)
# # # #         self.contact_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 14))
# # # #         self.contact_entry.pack(pady=5)

# # # #         ctk.CTkLabel(self.frame, text="Medical History:", font=("Roboto", 14)).pack(pady=5)
# # # #         self.history_entry = ctk.CTkTextbox(self.frame, width=300, height=100, font=("Roboto", 14))
# # # #         self.history_entry.pack(pady=5)

# # # #         # Buttons
# # # #         ctk.CTkButton(
# # # #             self.frame,
# # # #             text="Save Patient",
# # # #             fg_color="#2ECC71",
# # # #             hover_color="#27AE60",
# # # #             font=("Roboto", 14, "bold"),
# # # #             command=self.save_patient
# # # #         ).pack(pady=10)
# # # #         ctk.CTkButton(
# # # #             self.frame,
# # # #             text="Back",
# # # #             fg_color="#E74C3C",
# # # #             hover_color="#C0392B",
# # # #             font=("Roboto", 14, "bold"),
# # # #             command=self.app.show_dashboard
# # # #         ).pack(pady=10)

# # # #     def save_patient(self):
# # # #         """Validate and save patient data."""
# # # #         name = self.name_entry.get()
# # # #         age = self.age_entry.get()
# # # #         gender = self.gender_entry.get()
# # # #         contact = self.contact_entry.get()
# # # #         medical_history = self.history_entry.get("1.0", "end-1c").strip()

# # # #         if not name:
# # # #             messagebox.showerror("Error", "Name is required")
# # # #             return
# # # #         try:
# # # #             age = int(age) if age else None
# # # #         except ValueError:
# # # #             messagebox.showerror("Error", "Invalid age")
# # # #             return

# # # #         if self.app.db.add_patient(name, age, gender, contact, medical_history):
# # # #             messagebox.showinfo("Success", "Patient added successfully")
# # # #             self.app.show_dashboard()

# # # # # Step 6: Add Prescription Screen Class
# # # # # Purpose: Allows creating a new prescription
# # # # # Why: Core feature for prescription management
# # # # class AddPrescriptionScreen:
# # # #     def __init__(self, app):
# # # #         self.app = app
# # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#EDF2F4")
# # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

# # # #         # Title
# # # #         ctk.CTkLabel(
# # # #             self.frame,
# # # #             text="Add Prescription",
# # # #             font=("Roboto", 20, "bold"),
# # # #             text_color="#2B2D42"
# # # #         ).pack(pady=20)

# # # #         # Form Fields
# # # #         ctk.CTkLabel(self.frame, text="Patient ID:", font=("Roboto", 14)).pack(pady=5)
# # # #         self.patient_id_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 14))
# # # #         self.patient_id_entry.pack(pady=5)

# # # #         ctk.CTkLabel(self.frame, text="Medicines (e.g., Paracetamol, 500mg, 2x daily, 5 days):", font=("Roboto", 14)).pack(pady=5)
# # # #         self.medicines_entry = ctk.CTkTextbox(self.frame, width=300, height=100, font=("Roboto", 14))
# # # #         self.medicines_entry.pack(pady=5)

# # # #         ctk.CTkLabel(self.frame, text="Instructions:", font=("Roboto", 14)).pack(pady=5)
# # # #         self.instructions_entry = ctk.CTkTextbox(self.frame, width=300, height=100, font=("Roboto", 14))
# # # #         self.instructions_entry.pack(pady=5)

# # # #         # Buttons
# # # #         ctk.CTkButton(
# # # #             self.frame,
# # # #             text="Save Prescription",
# # # #             fg_color="#2ECC71",
# # # #             hover_color="#27AE60",
# # # #             font=("Roboto", 14, "bold"),
# # # #             command=self.save_prescription
# # # #         ).pack(pady=10)
# # # #         ctk.CTkButton(
# # # #             self.frame,
# # # #             text="Back",
# # # #             fg_color="#E74C3C",
# # # #             hover_color="#C0392B",
# # # #             font=("Roboto", 14, "bold"),
# # # #             command=self.app.show_dashboard
# # # #         ).pack(pady=10)

# # # #     def save_prescription(self):
# # # #         """Validate and save prescription data."""
# # # #         patient_id = self.patient_id_entry.get()
# # # #         medicines = self.medicines_entry.get("1.0", "end-1c").strip()
# # # #         instructions = self.instructions_entry.get("1.0", "end-1c").strip()

# # # #         if not patient_id or not medicines:
# # # #             messagebox.showerror("Error", "Patient ID and medicines are required")
# # # #             return
# # # #         try:
# # # #             patient_id = int(patient_id)
# # # #         except ValueError:
# # # #             messagebox.showerror("Error", "Invalid Patient ID")
# # # #             return

# # # #         if self.app.db.add_prescription(patient_id, self.app.current_doctor, medicines, instructions):
# # # #             messagebox.showinfo("Success", "Prescription added successfully")
# # # #             self.app.show_dashboard()

# # # # # Step 7: View Patients Screen Class
# # # # # Purpose: Displays a table of all patients
# # # # # Why: Allows doctors to view patient records
# # # # class ViewPatientsScreen:
# # # #     def __init__(self, app):
# # # #         self.app = app
# # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#EDF2F4")
# # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

# # # #         # Title
# # # #         ctk.CTkLabel(
# # # #             self.frame,
# # # #             text="Patient List",
# # # #             font=("Roboto", 20, "bold"),
# # # #             text_color="#2B2D42"
# # # #         ).pack(pady=20)

# # # #         # Patient Table
# # # #         self.tree = ttk.Treeview(
# # # #             self.frame,
# # # #             columns=("ID", "Name", "Age", "Gender", "Contact"),
# # # #             show="headings",
# # # #             style="Treeview"
# # # #         )
# # # #         self.tree.heading("ID", text="ID")
# # # #         self.tree.heading("Name", text="Name")
# # # #         self.tree.heading("Age", text="Age")
# # # #         self.tree.heading("Gender", text="Gender")
# # # #         self.tree.heading("Contact", text="Contact")
# # # #         self.tree.column("ID", width=50)
# # # #         self.tree.column("Name", width=150)
# # # #         self.tree.column("Age", width=50)
# # # #         self.tree.column("Gender", width=80)
# # # #         self.tree.column("Contact", width=120)
# # # #         self.tree.pack(pady=10, fill="both", expand=True)

# # # #         # Load Patients
# # # #         self.load_patients()

# # # #         # Back Button
# # # #         ctk.CTkButton(
# # # #             self.frame,
# # # #             text="Back",
# # # #             fg_color="#E74C3C",
# # # #             hover_color="#C0392B",
# # # #             font=("Roboto", 14, "bold"),
# # # #             command=self.app.show_dashboard
# # # #         ).pack(pady=10)

# # # #     def load_patients(self):
# # # #         """Load patients into the table."""
# # # #         for item in self.tree.get_children():
# # # #             self.tree.delete(item)
# # # #         patients = self.app.db.get_patients()
# # # #         for patient in patients:
# # # #             self.tree.insert("", "end", values=patient)

# # # # # Step 8: Run the Application
# # # # if __name__ == "__main__":
# # # #     root = ctk.CTk()
# # # #     app = PrescriptionApp(root)
# # # #     root.mainloop()











import customtkinter as ctk
from tkinter import messagebox, ttk
import pyodbc
from datetime import datetime

# Step 1: Database Handler Class
class DatabaseHandler:
    def __init__(self):
        self.conn_str = (
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=localhost;"  # Replace with your server name
            "DATABASE=PrescriptionSystem;"
            "Trusted_Connection=yes;"  # Windows Authentication
            # For SQL Authentication: "UID=sa;PWD=your_password;"
        )

    def connect(self):
        """Connect to SQL Server and return connection and cursor."""
        try:
            conn = pyodbc.connect(self.conn_str)
            return conn, conn.cursor()
        except pyodbc.Error as e:
            messagebox.showerror("Database Error", f"Connection failed: {e}")
            return None, None

    def authenticate_doctor(self, username, password):
        """Check if doctor credentials are valid. Return DoctorID if valid."""
        conn, cursor = self.connect()
        if not conn:
            return None
        try:
            query = "SELECT DoctorID FROM Doctors WHERE Username = ? AND Password = ?"
            print(f"Executing query: {query} with params: {username}, {password}")
            cursor.execute(query, (username, password))
            result = cursor.fetchone()
            conn.close()
            return result[0] if result else None
        except pyodbc.Error as e:
            messagebox.showerror("Database Error", f"Login error: {e}")
            conn.close()
            return None

    def add_patient(self, name, age, gender, contact, medical_history):
        """Insert a new patient into the Patients table."""
        conn, cursor = self.connect()
        if not conn:
            return False
        try:
            cursor.execute(
                """
                INSERT INTO Patients (Name, Age, Gender, Contact, MedicalHistory)
                VALUES (?, ?, ?, ?, ?)
                """,
                (name, age, gender, contact, medical_history)
            )
            conn.commit()
            conn.close()
            return True
        except pyodbc.Error as e:
            messagebox.showerror("Database Error", f"Error adding patient: {e}")
            conn.close()
            return False

    def add_prescription(self, patient_id, doctor_id, medicines, instructions):
        """Insert a new prescription into the Prescriptions table."""
        conn, cursor = self.connect()
        if not conn:
            return False
        try:
            cursor.execute("SELECT PatientID FROM Patients WHERE PatientID = ?", (patient_id,))
            if not cursor.fetchone():
                messagebox.showerror("Error", "Patient not found")
                conn.close()
                return False
            date = datetime.now().strftime("%Y-%m-%d")
            cursor.execute(
                """
                INSERT INTO Prescriptions (PatientID, DoctorID, PrescriptionDate, Medicines, Instructions)
                VALUES (?, ?, ?, ?, ?)
                """,
                (patient_id, doctor_id, date, medicines, instructions)
            )
            conn.commit()
            conn.close()
            return True
        except pyodbc.Error as e:
            messagebox.showerror("Database Error", f"Error adding prescription: {e}")
            conn.close()
            return False

    def get_patients(self):
        """Retrieve all patients for display."""
        conn, cursor = self.connect()
        if not conn:
            return []
        try:
            cursor.execute("SELECT PatientID, Name, Age, Gender, Contact FROM Patients")
            patients = cursor.fetchall()
            conn.close()
            return patients
        except pyodbc.Error as e:
            messagebox.showerror("Database Error", f"Error fetching patients: {e}")
            conn.close()
            return []

    def get_prescriptions(self):
        """Retrieve all prescriptions with patient names for display."""
        conn, cursor = self.connect()
        if not conn:
            return []
        try:
            cursor.execute("""
                SELECT p.PrescriptionID, p.PrescriptionDate, p.Medicines, p.Instructions, pt.Name
                FROM Prescriptions p
                JOIN Patients pt ON p.PatientID = pt.PatientID
            """)
            prescriptions = cursor.fetchall()
            conn.close()
            return prescriptions
        except pyodbc.Error as e:
            messagebox.showerror("Database Error", f"Error fetching prescriptions: {e}")
            conn.close()
            return []

# Step 2: Main Application Class
class PrescriptionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Prescription System")
        self.root.geometry("800x600")
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.db = DatabaseHandler()
        self.current_doctor = None

        self.show_login_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_login_screen(self):
        self.clear_screen()
        LoginScreen(self)

    def show_dashboard(self):
        self.clear_screen()
        DashboardScreen(self)

    def show_add_patient(self):
        self.clear_screen()
        AddPatientScreen(self)

    def show_add_prescription(self):
        self.clear_screen()
        AddPrescriptionScreen(self)

    def show_view_patients(self):
        self.clear_screen()
        ViewPatientsScreen(self)

    def show_view_prescriptions(self):
        self.clear_screen()
        ViewPrescriptionsScreen(self)

# Step 3: Login Screen Class
class LoginScreen:
    def __init__(self, app):
        self.app = app
        self.frame = ctk.CTkFrame(self.app.root, fg_color="#EDF2F4")
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Digital Prescription System",
            font=("jokerman", 40, "bold"),
            text_color="#2B2D42"
        ).pack(pady=30)

        ctk.CTkLabel(self.frame, text="Username:", font=("Roboto", 16)).pack(pady=5)
        self.username_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 16))
        self.username_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Password:", font=("arial", 16)).pack(pady=5)
        self.password_entry = ctk.CTkEntry(self.frame, width=300, font=("arialz", 14), show="*")
        self.password_entry.pack(pady=5)

        ctk.CTkButton(
            self.frame,
            text="Login",
            fg_color="#3498DB",
            hover_color="#2980B9",
            font=("Roboto", 16, "bold"),
            command=self.login
        ).pack(pady=20)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if not username or not password:
            messagebox.showerror("Error", "Please enter username and password")
            return
        print(f"Attempting login with username: {username}, password: {password}")
        doctor_id = self.app.db.authenticate_doctor(username, password)
        print(f"Doctor ID returned: {doctor_id}")
        if doctor_id:
            self.app.current_doctor = doctor_id
            self.app.show_dashboard()
        else:
            messagebox.showerror("Error", "Invalid username or password")

# Step 4: Dashboard Screen Class
class DashboardScreen:
    def __init__(self, app):
        self.app = app
        self.frame = ctk.CTkFrame(self.app.root, fg_color="#EDF2F4")
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Welcome, Doctor!",
            font=("Roboto", 30, "bold"),
            text_color="#2B2D42"
        ).pack(pady=30)

        ctk.CTkButton(
            self.frame,
            text="Add Patient",
            fg_color="#3498DB",
            hover_color="#2980B9",
            font=("Roboto", 14, "bold"),
            command=self.app.show_add_patient
        ).pack(pady=10)
        ctk.CTkButton(
            self.frame,
            text="Add Prescription",
            fg_color="#3498DB",
            hover_color="#2980B9",
            font=("Roboto", 14, "bold"),
            command=self.app.show_add_prescription
        ).pack(pady=10)
        ctk.CTkButton(
            self.frame,
            text="View Patients",
            fg_color="#3498DB",
            hover_color="#2980B9",
            font=("Roboto", 14, "bold"),
            command=self.app.show_view_patients
        ).pack(pady=10)
        ctk.CTkButton(
            self.frame,
            text="View Prescriptions",
            fg_color="#3498DB",
            hover_color="#2980B9",
            font=("Roboto", 14, "bold"),
            command=self.app.show_view_prescriptions
        ).pack(pady=10)
        ctk.CTkButton(
            self.frame,
            text="Logout",
            fg_color="#E74C3C",
            hover_color="#C0392B",
            font=("Roboto", 14, "bold"),
            command=self.app.show_login_screen
        ).pack(pady=10)

# Step 5: Add Patient Screen Class
class AddPatientScreen:
    def __init__(self, app):
        self.app = app
        self.frame = ctk.CTkFrame(self.app.root, fg_color="#EDF2F4")
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Add New Patient",
            font=("Roboto", 20, "bold"),
            text_color="#2B2D42"
        ).pack(pady=20)

        ctk.CTkLabel(self.frame, text="Name:", font=("Roboto", 14)).pack(pady=5)
        self.name_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 14))
        self.name_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Age:", font=("Roboto", 14)).pack(pady=5)
        self.age_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 14))
        self.age_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Gender:", font=("Roboto", 14)).pack(pady=5)
        self.gender_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 14))
        self.gender_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Contact:", font=("Roboto", 14)).pack(pady=5)
        self.contact_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 14))
        self.contact_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Medical History:", font=("Roboto", 14)).pack(pady=5)
        self.history_entry = ctk.CTkTextbox(self.frame, width=300, height=100, font=("Roboto", 14))
        self.history_entry.pack(pady=5)

        ctk.CTkButton(
            self.frame,
            text="Save Patient",
            fg_color="#2ECC71",
            hover_color="#27AE60",
            font=("Roboto", 14, "bold"),
            command=self.save_patient
        ).pack(pady=10)
        ctk.CTkButton(
            self.frame,
            text="Back",
            fg_color="#E74C3C",
            hover_color="#C0392B",
            font=("Roboto", 14, "bold"),
            command=self.app.show_dashboard
        ).pack(pady=10)

    def save_patient(self):
        name = self.name_entry.get()
        age = self.age_entry.get()
        gender = self.gender_entry.get()
        contact = self.contact_entry.get()
        medical_history = self.history_entry.get("1.0", "end-1c").strip()

        if not name:
            messagebox.showerror("Error", "Name is required")
            return
        try:
            age = int(age) if age else None
        except ValueError:
            messagebox.showerror("Error", "Invalid age")
            return

        if self.app.db.add_patient(name, age, gender, contact, medical_history):
            messagebox.showinfo("Success", "Patient added successfully")
            self.app.show_dashboard()

# Step 6: Add Prescription Screen Class
class AddPrescriptionScreen:
    def __init__(self, app):
        self.app = app
        self.frame = ctk.CTkFrame(self.app.root, fg_color="#EDF2F4")
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Add Prescription",
            font=("Roboto", 20, "bold"),
            text_color="#2B2D42"
        ).pack(pady=20)

        ctk.CTkLabel(self.frame, text="Patient ID:", font=("Roboto", 14)).pack(pady=5)
        self.patient_id_entry = ctk.CTkEntry(self.frame, width=300, font=("Roboto", 14))
        self.patient_id_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Medicines (e.g., Paracetamol, 500mg, 2x daily, 5 days):", font=("Roboto", 14)).pack(pady=5)
        self.medicines_entry = ctk.CTkTextbox(self.frame, width=300, height=100, font=("Roboto", 14))
        self.medicines_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Instructions:", font=("Roboto", 14)).pack(pady=5)
        self.instructions_entry = ctk.CTkTextbox(self.frame, width=300, height=100, font=("Roboto", 14))
        self.instructions_entry.pack(pady=5)

        ctk.CTkButton(
            self.frame,
            text="Save Prescription",
            fg_color="#2ECC71",
            hover_color="#27AE60",
            font=("Roboto", 14, "bold"),
            command=self.save_prescription
        ).pack(pady=10)
        ctk.CTkButton(
            self.frame,
            text="Back",
            fg_color="#E74C3C",
            hover_color="#C0392B",
            font=("Roboto", 14, "bold"),
            command=self.app.show_dashboard
        ).pack(pady=10)

    def save_prescription(self):
        patient_id = self.patient_id_entry.get()
        medicines = self.medicines_entry.get("1.0", "end-1c").strip()
        instructions = self.instructions_entry.get("1.0", "end-1c").strip()

        if not patient_id or not medicines:
            messagebox.showerror("Error", "Patient ID and medicines are required")
            return
        try:
            patient_id = int(patient_id)
        except ValueError:
            messagebox.showerror("Error", "Invalid Patient ID")
            return

        if self.app.db.add_prescription(patient_id, self.app.current_doctor, medicines, instructions):
            messagebox.showinfo("Success", "Prescription added successfully")
            self.app.show_dashboard()

# Step 7: View Patients Screen Class
class ViewPatientsScreen:
    def __init__(self, app):
        self.app = app
        self.frame = ctk.CTkFrame(self.app.root, fg_color="#EDF2F4")
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Patient List",
            font=("Roboto", 20, "bold"),
            text_color="#2B2D42"
        ).pack(pady=20)

        self.tree = ttk.Treeview(
            self.frame,
            columns=("ID", "Name", "Age", "Gender", "Contact"),
            show="headings",
            style="Treeview"
        )
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Age", text="Age")
        self.tree.heading("Gender", text="Gender")
        self.tree.heading("Contact", text="Contact")
        self.tree.column("ID", width=50)
        self.tree.column("Name", width=150)
        self.tree.column("Age", width=50)
        self.tree.column("Gender", width=80)
        self.tree.column("Contact", width=120)
        self.tree.pack(pady=10, fill="both", expand=True)

        self.load_patients()

        ctk.CTkButton(
            self.frame,
            text="Back",
            fg_color="#E74C3C",
            hover_color="#C0392B",
            font=("Roboto", 14, "bold"),
            command=self.app.show_dashboard
        ).pack(pady=10)

    def load_patients(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        patients = self.app.db.get_patients()
        for patient in patients:
            self.tree.insert("", "end", values=patient)

# Step 8: View Prescriptions Screen Class
class ViewPrescriptionsScreen:
    def __init__(self, app):
        self.app = app
        self.frame = ctk.CTkFrame(self.app.root, fg_color="#EDF2F4")
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Prescription List",
            font=("Roboto", 20, "bold"),
            text_color="#2B2D42"
        ).pack(pady=20)

        self.tree = ttk.Treeview(
            self.frame,
            columns=("ID", "Date", "Patient", "Medicines", "Instructions"),
            show="headings",
            style="Treeview"
        )
        self.tree.heading("ID", text="ID")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Patient", text="Patient Name")
        self.tree.heading("Medicines", text="Medicines")
        self.tree.heading("Instructions", text="Instructions")
        self.tree.column("ID", width=50)
        self.tree.column("Date", width=100)
        self.tree.column("Patient", width=150)
        self.tree.column("Medicines", width=200)
        self.tree.column("Instructions", width=200)
        self.tree.pack(pady=10, fill="both", expand=True)

        self.load_prescriptions()

        ctk.CTkButton(
            self.frame,
            text="Back",
            fg_color="#E74C3C",
            hover_color="#C0392B",
            font=("Roboto", 14, "bold"),
            command=self.app.show_dashboard
        ).pack(pady=10)

    def load_prescriptions(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        prescriptions = self.app.db.get_prescriptions()
        for prescription in prescriptions:
            self.tree.insert("", "end", values=prescription)

# Step 9: Run the Application
if __name__ == "__main__":
    root = ctk.CTk()
    app = PrescriptionApp(root)
    root.mainloop()



















# import customtkinter as ctk
# from tkinter import messagebox, ttk
# import pyodbc
# from datetime import datetime

# # Step 1: Database Handler Class
# class DatabaseHandler:
#     def _init_(self):
#         self.conn_str = (
#             "DRIVER={ODBC Driver 17 for SQL Server};"
#             "SERVER=localhost;"  # Replace with your server name
#             "DATABASE=PrescriptionSystem;"
#             "Trusted_Connection=yes;"  # Windows Authentication
#             # For SQL Authentication:"UID=sa;PWD=your_password;"
#         )

#     def connect(self):
#         """Connect to SQL Server and return connection and cursor."""
#         try:
#             conn = pyodbc.connect(self.conn_str)
#             return conn, conn.cursor()
#         except pyodbc.Error as e:
#             messagebox.showerror("Database Error", f"Connection failed: {e}")
#             return None, None

#     def authenticate_doctor(self, username, password):
#         """Check if doctor credentials are valid. Return DoctorID if valid."""
#         conn, cursor = self.connect()
#         if not conn:
#             return None
#         try:
#             query = "SELECT DoctorID FROM Doctors WHERE Username = ? AND Password = ?"
#             print(f"Executing query: {query} with params: {username}, {password}")
#             cursor.execute(query, (username, password))
#             result = cursor.fetchone()
#             conn.close()
#             return result[0] if result else None
#         except pyodbc.Error as e:
#             messagebox.showerror("Database Error", f"Login error: {e}")
#             conn.close()
#             return None

#     def add_patient(self, name, age, gender, contact, medical_history):
#         """Insert a new patient into the Patients table."""
#         conn, cursor = self.connect()
#         if not conn:
#             return False
#         try:
#             cursor.execute(
#                 """
#                 INSERT INTO Patients (Name, Age, Gender, Contact, MedicalHistory)
#                 VALUES (?, ?, ?, ?, ?)
#                 """,
#                 (name, age, gender, contact, medical_history)
#             )
#             conn.commit()
#             conn.close()
#             return True
#         except pyodbc.Error as e:
#             messagebox.showerror("Database Error", f"Error adding patient: {e}")
#             conn.close()
#             return False

#     def add_prescription(self, patient_id, doctor_id, medicines, instructions):
#         """Insert a new prescription into the Prescriptions table."""
#         conn, cursor = self.connect()
#         if not conn:
#             return False
#         try:
#             cursor.execute("SELECT PatientID FROM Patients WHERE PatientID = ?", (patient_id,))
#             if not cursor.fetchone():
#                 messagebox.showerror("Error", "Patient not found")
#                 conn.close()
#                 return False
#             date = datetime.now().strftime("%Y-%m-%d")
#             cursor.execute(
#                 """
#                 INSERT INTO Prescriptions (PatientID, DoctorID, PrescriptionDate, Medicines, Instructions)
#                 VALUES (?, ?, ?, ?, ?)
#                 """,
#                 (patient_id, doctor_id, date, medicines, instructions)
#             )
#             conn.commit()
#             conn.close()
#             return True
#         except pyodbc.Error as e:
#             messagebox.showerror("Database Error", f"Error adding prescription: {e}")
#             conn.close()
#             return False

#     def get_patients(self):
#         """Retrieve all patients for display."""
#         conn, cursor = self.connect()
#         if not conn:
#             return []
#         try:
#             cursor.execute("SELECT PatientID, Name, Age, Gender, Contact FROM Patients")
#             patients = cursor.fetchall()
#             conn.close()
#             return patients
#         except pyodbc.Error as e:
#             messagebox.showerror("Database Error", f"Error fetching patients: {e}")
#             conn.close()
#             return []

#     def get_prescriptions(self):
#         """Retrieve all prescriptions with patient names for display."""
#         conn, cursor = self.connect()
#         if not conn:
#             return []
#         try:
#             cursor.execute("""
#                 SELECT p.PrescriptionID, p.PrescriptionDate, p.Medicines, p.Instructions, pt.Name
#                 FROM Prescriptions p
#                 JOIN Patients pt ON p.PatientID = pt.PatientID
#             """)
#             prescriptions = cursor.fetchall()
#             conn.close()
#             return prescriptions
#         except pyodbc.Error as e:
#             messagebox.showerror("Database Error", f"Error fetching prescriptions: {e}")
#             conn.close()
#             return []

# # Step 2: Main Application Class
# class PrescriptionApp:
#     def _init_(self, root):
#         self.root = root
#         self.root.title("Digital Prescription System")
#         self.root.geometry("800x600")
#         ctk.set_appearance_mode("light")
#         ctk.set_default_color_theme("blue")

#         self.db = DatabaseHandler()
#         self.current_doctor = None

#         self.show_login_screen()

#     def clear_screen(self):
#         for widget in self.root.winfo_children():
#             widget.destroy()

#     def show_login_screen(self):
#         self.clear_screen()
#         LoginScreen(self)

#     def show_dashboard(self):
#         self.clear_screen()
#         DashboardScreen(self)

#     def show_add_patient(self):
#         self.clear_screen()
#         AddPatientScreen(self)

#     def show_add_prescription(self):
#         self.clear_screen()
#         AddPrescriptionScreen(self)

#     def show_view_patients(self):
#         self.clear_screen()
#         ViewPatientsScreen(self)

#     def show_view_prescriptions(self):
#         self.clear_screen()
#         ViewPrescriptionsScreen(self)

# # Step 3: Login Screen Class
# class LoginScreen:
#     def _init_(self, app):
#         self.app = app
#         self.frame = ctk.CTkFrame(self.app.root, fg_color="#D6D0D4")  # Changed to aqua background
#         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

#         ctk.CTkLabel(
#             self.frame,
#             text="Digital Prescription System",
#             font=("jokerman", 40, "bold"),
#             text_color="#2B2D42"
#         ).pack(pady=30)

#         ctk.CTkLabel(self.frame, text="Username:", font=("Roboto", 14)).pack(pady=8)
#         self.username_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14 ))  # Increased width
#         self.username_entry.pack(pady=5)

#         ctk.CTkLabel(self.frame, text="Password:", font=("Roboto", 14)).pack(pady=8)
#         self.password_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14 ), show="*")  # Increased width
#         self.password_entry.pack(pady=5)

#         ctk.CTkButton(
#             self.frame,
#             text="Login",
#             fg_color="#060D11",
#             hover_color="#2980B9",
#             font=("Roboto", 14, "bold"),
#             command=self.login
#         ).pack(pady=20)

#     def login(self):
#         username = self.username_entry.get()
#         password = self.password_entry.get()
#         if not username or not password:
#             messagebox.showerror("Error", "Please enter username and password")
#             return
#         print(f"Attempting login with username: {username}, password: {password}")
#         doctor_id = self.app.db.authenticate_doctor(username, password)
#         print(f"Doctor ID returned: {doctor_id}")
#         if doctor_id:
#             self.app.current_doctor = doctor_id
#             self.app.show_dashboard()
#         else:
#             messagebox.showerror("Error", "Invalid username or password")

# # Step 4: Dashboard Screen Class
# class DashboardScreen:
#     def _init_(self, app):
#         self.app = app
#         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")  # Changed to aqua background
#         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

#         ctk.CTkLabel(
#             self.frame,
#             text="Welcome, Doctor!",
#             font=("Roboto", 40, "bold"),
#             text_color="#0D0E0F"
#         ).pack(pady=30)

#         ctk.CTkButton(
#             self.frame,
#             text="Add Patient",
#             fg_color="#060607",
#             hover_color="#6994E4",
#             font=("Roboto", 30, "bold"),
#             command=self.app.show_add_patient
#         ).pack(pady=20)
#         ctk.CTkButton(
#             self.frame,
#             text="Add Prescription",
#             fg_color="#090B0C",
#             hover_color="#79C2EC",
#             font=("Roboto",30, "bold"),
#             command=self.app.show_add_prescription
#         ).pack(pady=20)
#         ctk.CTkButton(
#             self.frame,
#             text="View Patients",
#             fg_color="#0F1013",
#             hover_color="#7CB6E2",
#             font=("Roboto", 30, "bold"),
#             command=self.app.show_view_patients
#         ).pack(pady=20)
#         ctk.CTkButton(
#             self.frame,
#             text="View Prescriptions",
#             fg_color="#0B0D0E",
#             hover_color="#8DC8F0",
#             font=("Roboto", 30, "bold"),
#             command=self.app.show_view_prescriptions
#         ).pack(pady=20)
#         ctk.CTkButton(
#             self.frame,
#             text="Logout",
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             font=("Roboto", 30, "bold"),
#             command=self.app.show_login_screen
#         ).pack(pady=20)

# # Step 5: Add Patient Screen Class
# class AddPatientScreen:
#     def _init_(self, app):
#         self.app = app
#         self.frame = ctk.CTkFrame(self.app.root, fg_color="#ABC6D4")  # Changed to aqua background
#         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

#         ctk.CTkLabel(
#             self.frame,
#             text="Add New Patient",
#             font=("Roboto", 40, "bold"),
#             text_color="#2B2D42"
#         ).pack(pady=20)

#         ctk.CTkLabel(self.frame, text="Name:", font=("Roboto", 14)).pack(pady=5)
#         self.name_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
#         self.name_entry.pack(pady=5)

#         ctk.CTkLabel(self.frame, text="Age:", font=("Roboto", 14)).pack(pady=5)
#         self.age_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
#         self.age_entry.pack(pady=5)

#         ctk.CTkLabel(self.frame, text="Gender:", font=("Roboto", 14)).pack(pady=5)
#         self.gender_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
#         self.gender_entry.pack(pady=5)

#         ctk.CTkLabel(self.frame, text="Contact:", font=("Roboto", 14)).pack(pady=5)
#         self.contact_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
#         self.contact_entry.pack(pady=5)

#         ctk.CTkLabel(self.frame, text="Medical History:", font=("Roboto", 14)).pack(pady=5)
#         self.history_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))  # Increased size
#         self.history_entry.pack(pady=5)

#         ctk.CTkButton(
#             self.frame,
#             text="Save Patient",
#             fg_color="#2ECC71",
#             hover_color="#27AE60",
#             font=("Roboto", 14, "bold"),
#             command=self.save_patient
#         ).pack(pady=10)
#         ctk.CTkButton(
#             self.frame,
#             text="Back",
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             font=("Roboto", 14, "bold"),
#             command=self.app.show_dashboard
#         ).pack(pady=10)

#     def save_patient(self):
#         name = self.name_entry.get()
#         age = self.age_entry.get()
#         gender = self.gender_entry.get()
#         contact = self.contact_entry.get()
#         medical_history = self.history_entry.get("1.0", "end-1c").strip()

#         if not name:
#             messagebox.showerror("Error", "Name is required")
#             return
#         try:
#             age = int(age) if age else None
#         except ValueError:
#             messagebox.showerror("Error", "Invalid age")
#             return

#         if self.app.db.add_patient(name, age, gender, contact, medical_history):
#             messagebox.showinfo("Success", "Patient added successfully")
#             self.app.show_dashboard()

# # Step 6: Add Prescription Screen Class
# class AddPrescriptionScreen:
#     def _init_(self, app):
#         self.app = app
#         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")  # Changed to aqua background
#         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

#         ctk.CTkLabel(
#             self.frame,
#             text="Add Prescription",
#             font=("Roboto", 20, "bold"),
#             text_color="#2B2D42"
#         ).pack(pady=20)

#         ctk.CTkLabel(self.frame, text="Patient ID:", font=("book antique", 14)).pack(pady=5)
#         self.patient_id_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
#         self.patient_id_entry.pack(pady=5)

#         ctk.CTkLabel(self.frame, text="Medicines (e.g., Paracetamol, 500mg, 2x daily, 5 days):", font=("Roboto", 14)).pack(pady=5)
#         self.medicines_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))  # Increased size
#         self.medicines_entry.pack(pady=5)

#         ctk.CTkLabel(self.frame, text="Instructions:", font=("Roboto", 14)).pack(pady=5)
#         self.instructions_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))  # Increased size
#         self.instructions_entry.pack(pady=5)

#         ctk.CTkButton(
#             self.frame,
#             text="Save Prescription",
#             fg_color="#2ECC71",
#             hover_color="#27AE60",
#             font=("Roboto", 14, "bold"),
#             command=self.save_prescription
#         ).pack(pady=10)
#         ctk.CTkButton(
#             self.frame,
#             text="Back",
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             font=("Roboto", 14, "bold"),
#             command=self.app.show_dashboard
#         ).pack(pady=10)

#     def save_prescription(self):
#         patient_id = self.patient_id_entry.get()
#         medicines = self.medicines_entry.get("1.0", "end-1c").strip()
#         instructions = self.instructions_entry.get("1.0", "end-1c").strip()

#         if not patient_id or not medicines:
#             messagebox.showerror("Error", "Patient ID and medicines are required")
#             return
#         try:
#             patient_id = int(patient_id)
#         except ValueError:
#             messagebox.showerror("Error", "Invalid Patient ID")
#             return

#         if self.app.db.add_prescription(patient_id, self.app.current_doctor, medicines, instructions):
#             messagebox.showinfo("Success", "Prescription added successfully")
#             self.app.show_dashboard()

# # Step 7: View Patients Screen Class
# class ViewPatientsScreen:
#     def _init_(self, app):
#         self.app = app
#         self.frame = ctk.CTkFrame(self.app.root, fg_color="#93D1F3")  # Changed to aqua background
#         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

#         ctk.CTkLabel(
#             self.frame,
#             text="Patient List",
#             font=("Roboto", 20, "bold"),
#             text_color="#2B2D42"
#         ).pack(pady=20)

#         self.tree = ttk.Treeview(
#             self.frame,
#             columns=("ID", "Name", "Age", "Gender", "Contact"),
#             show="headings",
#             style="Treeview"
#         )

        
#         self.tree.heading("ID", text="ID")
#         self.tree.heading("Name", text="Name")
#         self.tree.heading("Age", text="Age")
#         self.tree.heading("Gender", text="Gender")
#         self.tree.heading("Contact", text="Contact")
#         self.tree.column("ID", width=50)
#         self.tree.column("Name", width=50)
#         self.tree.column("Age", width=50)
#         self.tree.column("Gender", width=80)
#         self.tree.column("Contact", width=50)
#         self.tree.pack(pady=10, fill="both", expand=True)

#         self.load_patients()

#         ctk.CTkButton(
#             self.frame,
#             text="Back",
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             font=("Roboto", 14, "bold"),
#             command=self.app.show_dashboard
#         ).pack(pady=10)

#     def load_patients(self):
#         for item in self.tree.get_children():
#             self.tree.delete(item)
#         patients = self.app.db.get_patients()
#         for patient in patients:
#             self.tree.insert("", "end", values=patient)

# # Step 8: View Prescriptions Screen Class
# class ViewPrescriptionsScreen:
#     def _init_(self, app):
#         self.app = app
#         self.frame = ctk.CTkFrame(self.app.root, fg_color="#80C8F1")  # Changed to aqua background
#         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

#         ctk.CTkLabel(
#             self.frame,
#             text="Prescription List",
#             font=("Roboto", 20, "bold"),
#             text_color="#2B2D42"
#         ).pack(pady=20)

#         self.tree = ttk.Treeview(
#             self.frame,
#             columns=("ID", "Date", "Patient", "Medicines", "Instructions"),
#             show="headings",
#             style="Treeview"
#         )
#         self.tree.heading("ID", text="ID")
#         self.tree.heading("Date", text="Date")
#         self.tree.heading("Patient", text="Patient Name")
#         self.tree.heading("Medicines", text="Medicines")
#         self.tree.heading("Instructions", text="Instructions")
#         self.tree.column("ID", width=40)
#         self.tree.column("Date", width=40)
#         self.tree.column("Patient", width=40)
#         self.tree.column("Medicines", width=40)
#         self.tree.column("Instructions", width=100)
#         self.tree.pack(pady=10, fill="both", expand=True)

#         self.load_prescriptions()

#         ctk.CTkButton(
#             self.frame,
#             text="Back",
#             fg_color="#E74C3C",
#             hover_color="#C0392B",
#             font=("Roboto", 14, "bold"),
#             command=self.app.show_dashboard
#         ).pack(pady=10)

#     def load_prescriptions(self):
#         for item in self.tree.get_children():
#             self.tree.delete(item)
#         prescriptions = self.app.db.get_prescriptions()
#         for prescription in prescriptions:
#             self.tree.insert("", "end", values=prescription)

# # Step 9: Run the Application
# if __name__ == "_main_":
#     root = ctk.CTk()
#     app = PrescriptionApp(root)
#     root.mainloop()