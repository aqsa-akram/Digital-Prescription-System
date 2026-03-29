# # # # # # # # # # # # # # # import customtkinter as ctk
# # # # # # # # # # # # # # # from tkinter import messagebox, ttk
# # # # # # # # # # # # # # # import pyodbc
# # # # # # # # # # # # # # # from datetime import datetime

# # # # # # # # # # # # # # # # Database Handler Class
# # # # # # # # # # # # # # # class DatabaseHandler:
# # # # # # # # # # # # # # #     def __init__(self):
# # # # # # # # # # # # # # #         self.conn_str = (
# # # # # # # # # # # # # # #             "DRIVER={ODBC Driver 17 for SQL Server};"
# # # # # # # # # # # # # # #             "SERVER=localhost;"
# # # # # # # # # # # # # # #             "DATABASE=MedicalPrescriptionDB;"
# # # # # # # # # # # # # # #             "Trusted_Connection=yes;"
# # # # # # # # # # # # # # #         )

# # # # # # # # # # # # # # #     def connect(self):
# # # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # # #             conn = pyodbc.connect(self.conn_str)
# # # # # # # # # # # # # # #             return conn, conn.cursor()
# # # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Connection failed: {e}")
# # # # # # # # # # # # # # #             return None, None

# # # # # # # # # # # # # # #     def authenticate_doctor(self, username, password):
# # # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # # #             return None
# # # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # # #             cursor.execute("SELECT DoctorID FROM Doctors WHERE Username = ? AND Password = ?", (username, password))
# # # # # # # # # # # # # # #             result = cursor.fetchone()
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return result[0] if result else None
# # # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Login error: {e}")
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return None

# # # # # # # # # # # # # # #     def add_patient(self, name, age, gender, contact, medical_history):
# # # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # # #             return False
# # # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # # #             cursor.execute(
# # # # # # # # # # # # # # #                 """
# # # # # # # # # # # # # # #                 INSERT INTO Patients (Name, Age, Gender, Contact, MedicalHistory)
# # # # # # # # # # # # # # #                 VALUES (?, ?, ?, ?, ?)
# # # # # # # # # # # # # # #                 """,
# # # # # # # # # # # # # # #                 (name, age, gender, contact, medical_history)
# # # # # # # # # # # # # # #             )
# # # # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return True
# # # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error adding patient: {e}")
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return False

# # # # # # # # # # # # # # #     def update_patient(self, patient_id, name, age, gender, contact, medical_history):
# # # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # # #             return False
# # # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # # #             cursor.execute(
# # # # # # # # # # # # # # #                 """
# # # # # # # # # # # # # # #                 UPDATE Patients
# # # # # # # # # # # # # # #                 SET Name = ?, Age = ?, Gender = ?, Contact = ?, MedicalHistory = ?
# # # # # # # # # # # # # # #                 WHERE PatientID = ?
# # # # # # # # # # # # # # #                 """,
# # # # # # # # # # # # # # #                 (name, age, gender, contact, medical_history, patient_id)
# # # # # # # # # # # # # # #             )
# # # # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return True
# # # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error updating patient: {e}")
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return False

# # # # # # # # # # # # # # #     def delete_patient(self, patient_id):
# # # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # # #             return False
# # # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # # #             cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
# # # # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return True
# # # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error deleting patient: {e}")
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return False

# # # # # # # # # # # # # # #     def get_patients(self, search_query=None):
# # # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # # #             return []
# # # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # # #             if search_query:
# # # # # # # # # # # # # # #                 cursor.execute("SELECT PatientID, Name, Age, Gender, Contact FROM Patients WHERE Name LIKE ?", ('%' + search_query + '%',))
# # # # # # # # # # # # # # #             else:
# # # # # # # # # # # # # # #                 cursor.execute("SELECT PatientID, Name, Age, Gender, Contact FROM Patients")
# # # # # # # # # # # # # # #             patients = cursor.fetchall()
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return patients
# # # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error fetching patients: {e}")
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return []

# # # # # # # # # # # # # # #     def add_prescription(self, patient_id, doctor_id, diagnosis, medicines):
# # # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # # #             return False
# # # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # # #             cursor.execute("SELECT PatientID FROM Patients WHERE PatientID = ?", (patient_id,))
# # # # # # # # # # # # # # #             if not cursor.fetchone():
# # # # # # # # # # # # # # #                 messagebox.showerror("Error", "Patient not found")
# # # # # # # # # # # # # # #                 conn.close()
# # # # # # # # # # # # # # #                 return False
# # # # # # # # # # # # # # #             date = datetime.now().strftime("%Y-%m-%d")
# # # # # # # # # # # # # # #             cursor.execute(
# # # # # # # # # # # # # # #                 """
# # # # # # # # # # # # # # #                 INSERT INTO Prescriptions (PatientID, DoctorID, PrescriptionDate, Diagnosis, Medicines, Status)
# # # # # # # # # # # # # # #                 VALUES (?, ?, ?, ?, ?, ?)
# # # # # # # # # # # # # # #                 """,
# # # # # # # # # # # # # # #                 (patient_id, doctor_id, date, diagnosis, medicines, 'Active')
# # # # # # # # # # # # # # #             )
# # # # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return True
# # # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error adding prescription: {e}")
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return False

# # # # # # # # # # # # # # #     def get_prescriptions(self, search_query=None):
# # # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # # #             return []
# # # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # # #             if search_query:
# # # # # # # # # # # # # # #                 cursor.execute("""
# # # # # # # # # # # # # # #                     SELECT p.PrescriptionID, p.PrescriptionDate, p.Diagnosis, p.Medicines, p.Status, pt.Name
# # # # # # # # # # # # # # #                     FROM Prescriptions p
# # # # # # # # # # # # # # #                     JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # # # # # # # #                     WHERE pt.Name LIKE ?
# # # # # # # # # # # # # # #                     """, ('%' + search_query + '%',))
# # # # # # # # # # # # # # #             else:
# # # # # # # # # # # # # # #                 cursor.execute("""
# # # # # # # # # # # # # # #                     SELECT p.PrescriptionID, p.PrescriptionDate, p.Diagnosis, p.Medicines, p.Status, pt.Name
# # # # # # # # # # # # # # #                     FROM Prescriptions p
# # # # # # # # # # # # # # #                     JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # # # # # # # #                 """)
# # # # # # # # # # # # # # #             prescriptions = cursor.fetchall()
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return prescriptions
# # # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error fetching prescriptions: {e}")
# # # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # # #             return []

# # # # # # # # # # # # # # # # Main Application Class
# # # # # # # # # # # # # # # class PrescriptionApp:
# # # # # # # # # # # # # # #     def __init__(self, root):
# # # # # # # # # # # # # # #         self.root = root
# # # # # # # # # # # # # # #         self.root.title("Digital Prescription System")
# # # # # # # # # # # # # # #         self.root.geometry("800x600")
# # # # # # # # # # # # # # #         ctk.set_appearance_mode("light")
# # # # # # # # # # # # # # #         ctk.set_default_color_theme("blue")
# # # # # # # # # # # # # # #         self.db = DatabaseHandler()
# # # # # # # # # # # # # # #         self.current_doctor = None
# # # # # # # # # # # # # # #         self.show_login_screen()

# # # # # # # # # # # # # # #     def clear_screen(self):
# # # # # # # # # # # # # # #         for widget in self.root.winfo_children():
# # # # # # # # # # # # # # #             widget.destroy()

# # # # # # # # # # # # # # #     def show_login_screen(self):
# # # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # # #         LoginScreen(self)

# # # # # # # # # # # # # # #     def show_dashboard(self):
# # # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # # #         DashboardScreen(self)

# # # # # # # # # # # # # # #     def show_add_patient(self):
# # # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # # #         AddPatientScreen(self)

# # # # # # # # # # # # # # #     def show_edit_patient(self, patient_id):
# # # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # # #         EditPatientScreen(self, patient_id)

# # # # # # # # # # # # # # #     def show_add_prescription(self):
# # # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # # #         AddPrescriptionScreen(self)

# # # # # # # # # # # # # # #     def show_view_patients(self):
# # # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # # #         ViewPatientsScreen(self)

# # # # # # # # # # # # # # #     def show_view_prescriptions(self):
# # # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # # #         ViewPrescriptionsScreen(self)

# # # # # # # # # # # # # # # # Login Screen Class
# # # # # # # # # # # # # # # class LoginScreen:
# # # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Digital Prescription System", font=("jokerman", 40, "bold"), text_color="#2B2D42").pack(pady=30)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Username:", font=("Roboto", 14)).pack(pady=8)
# # # # # # # # # # # # # # #         self.username_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # # #         self.username_entry.pack(pady=5)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Password:", font=("Roboto", 14)).pack(pady=8)
# # #         self.password_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14), show="*")
# # # # # # # # # # # # # # #         self.password_entry.pack(pady=5)
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Login", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.login).pack(pady=20)

# # # # # # # # # # # # # # #     def login(self):
# # # # # # # # # # # # # # #         username = self.username_entry.get()
# # # # # # # # # # # # # # #         password = self.password_entry.get()
# # # # # # # # # # # # # # #         if not username or not password:
# # # # # # # # # # # # # # #             messagebox.showerror("Error", "Please enter username and password")
# # # # # # # # # # # # # # #             return
# # # # # # # # # # # # # # #         doctor_id = self.app.db.authenticate_doctor(username, password)
# # # # # # # # # # # # # # #         if doctor_id:
# # # # # # # # # # # # # # #             self.app.current_doctor = doctor_id
# # # # # # # # # # # # # # #             self.app.show_dashboard()
# # # # # # # # # # # # # # #         else:
# # # # # # # # # # # # # # #             messagebox.showerror("Error", "Invalid username or password")

# # # # # # # # # # # # # # # # Dashboard Screen Class
# # # # # # # # # # # # # # # class DashboardScreen:
# # # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Welcome, Doctor!", font=("Roboto", 40, "bold"), text_color="#2B2D42").pack(pady=30)
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Add Patient", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.app.show_add_patient).pack(pady=10)
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Add Prescription", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.app.show_add_prescription).pack(pady=10)
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="View Patients", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.app.show_view_patients).pack(pady=10)
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="View Prescriptions", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.app.show_view_prescriptions).pack(pady=10)
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Logout", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_login_screen).pack(pady=10)

# # # # # # # # # # # # # # # # Add Patient Screen Class (Removed Address and DateOfBirth, Added Age)
# # # # # # # # # # # # # # # class AddPatientScreen:
# # # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Add New Patient", font=("Roboto", 20, "bold"), text_color="#2B2D42").pack(pady=20)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Name:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #         self.name_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # # #         self.name_entry.pack(pady=5)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Age:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #         self.age_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # # #         self.age_entry.pack(pady=5)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Gender:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #         self.gender_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # # #         self.gender_entry.pack(pady=5)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Contact:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #         self.contact_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # # #         self.contact_entry.pack(pady=5)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Medical History:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #         self.history_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))
# # # # # # # # # # # # # # #         self.history_entry.pack(pady=5)
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Save Patient", fg_color="#2ECC71", hover_color="#27AE60", font=("Roboto", 14, "bold"), command=self.save_patient).pack(pady=10)
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_dashboard).pack(pady=10)

# # # # # # # # # # # # # # #     def save_patient(self):
# # # # # # # # # # # # # # #         name = self.name_entry.get()
# # # # # # # # # # # # # # #         age = self.age_entry.get()
# # # # # # # # # # # # # # #         gender = self.gender_entry.get()
# # # # # # # # # # # # # # #         contact = self.contact_entry.get()
# # # # # # # # # # # # # # #         medical_history = self.history_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # # # # #         if not name:
# # # # # # # # # # # # # # #             messagebox.showerror("Error", "Name is required")
# # # # # # # # # # # # # # #             return
# # # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # # #             age = int(age) if age else None
# # # # # # # # # # # # # # #         except ValueError:
# # # # # # # # # # # # # # #             messagebox.showerror("Error", "Invalid age")
# # # # # # # # # # # # # # #             return
# # # # # # # # # # # # # # #         if self.app.db.add_patient(name, age, gender, contact, medical_history):
# # # # # # # # # # # # # # #             messagebox.showinfo("Success", "Patient added successfully")
# # # # # # # # # # # # # # #             self.app.show_dashboard()

# # # # # # # # # # # # # # # # Edit Patient Screen Class (Updated for Age)
# # # # # # # # # # # # # # # class EditPatientScreen:
# # # # # # # # # # # # # # #     def __init__(self, app, patient_id):
# # # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # # #         self.patient_id = patient_id
# # # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Edit Patient", font=("Roboto", 20, "bold"), text_color="#2B2D42").pack(pady=20)
# # # # # # # # # # # # # # #         self.load_patient_data()
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Save Changes", fg_color="#2ECC71", hover_color="#27AE60", font=("Roboto", 14, "bold"), command=self.save_changes).pack(pady=10)
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Delete Patient", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.delete_patient).pack(pady=10)
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_view_patients).pack(pady=10)

# # # # # # # # # # # # # # #     def load_patient_data(self):
# # # # # # # # # # # # # # #         patients = self.app.db.get_patients()
# # # # # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # # # # #             if patient[0] == self.patient_id:
# # # # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Name:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #                 self.name_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # # #                 self.name_entry.insert(0, patient[1])
# # # # # # # # # # # # # # #                 self.name_entry.pack(pady=5)
# # # # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Age:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #                 self.age_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # # #                 self.age_entry.insert(0, patient[2] if patient[2] is not None else "")
# # # # # # # # # # # # # # #                 self.age_entry.pack(pady=5)
# # # # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Gender:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #                 self.gender_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # # #                 self.gender_entry.insert(0, patient[3] if patient[3] is not None else "")
# # # # # # # # # # # # # # #                 self.gender_entry.pack(pady=5)
# # # # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Contact:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #                 self.contact_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # # #                 self.contact_entry.insert(0, patient[4] if patient[4] is not None else "")
# # # # # # # # # # # # # # #                 self.contact_entry.pack(pady=5)
# # # # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Medical History:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #                 self.history_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))
# # # # # # # # # # # # # # #                 self.history_entry.insert("1.0", patient[5] if patient[5] is not None else "N/A")
# # # # # # # # # # # # # # #                 self.history_entry.pack(pady=5)
# # # # # # # # # # # # # # #                 break

# # # # # # # # # # # # # # #     def save_changes(self):
# # # # # # # # # # # # # # #         name = self.name_entry.get()
# # # # # # # # # # # # # # #         age = self.age_entry.get()
# # # # # # # # # # # # # # #         gender = self.gender_entry.get()
# # # # # # # # # # # # # # #         contact = self.contact_entry.get()
# # # # # # # # # # # # # # #         medical_history = self.history_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # # # # #         if not name:
# # # # # # # # # # # # # # #             messagebox.showerror("Error", "Name is required")
# # # # # # # # # # # # # # #             return
# # # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # # #             age = int(age) if age else None
# # # # # # # # # # # # # # #         except ValueError:
# # # # # # # # # # # # # # #             messagebox.showerror("Error", "Invalid age")
# # # # # # # # # # # # # # #             return
# # # # # # # # # # # # # # #         if self.app.db.update_patient(self.patient_id, name, age, gender, contact, medical_history):
# # # # # # # # # # # # # # #             messagebox.showinfo("Success", "Patient updated successfully")
# # # # # # # # # # # # # # #             self.app.show_view_patients()

# # # # # # # # # # # # # # #     def delete_patient(self):
# # # # # # # # # # # # # # #         if messagebox.askyesno("Confirm", "Are you sure you want to delete this patient?"):
# # # # # # # # # # # # # # #             if self.app.db.delete_patient(self.patient_id):
# # # # # # # # # # # # # # #                 messagebox.showinfo("Success", "Patient deleted successfully")
# # # # # # # # # # # # # # #                 self.app.show_view_patients()

# # # # # # # # # # # # # # # # Add Prescription Screen Class (Removed Type and Quantity)
# # # # # # # # # # # # # # # class AddPrescriptionScreen:
# # # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Add Prescription", font=("Roboto", 20, "bold"), text_color="#2B2D42").pack(pady=20)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Patient ID:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #         self.patient_id_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # # #         self.patient_id_entry.pack(pady=5)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Diagnosis:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #         self.diagnosis_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))
# # # # # # # # # # # # # # #         self.diagnosis_entry.pack(pady=5)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Medicines:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # # #         self.medicines_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))
# # # # # # # # # # # # # # #         self.medicines_entry.pack(pady=5)
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Save Prescription", fg_color="#2ECC71", hover_color="#27AE60", font=("Roboto", 14, "bold"), command=self.save_prescription).pack(pady=10)
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_dashboard).pack(pady=10)

# # # # # # # # # # # # # # #     def save_prescription(self):
# # # # # # # # # # # # # # #         patient_id = self.patient_id_entry.get()
# # # # # # # # # # # # # # #         diagnosis = self.diagnosis_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # # # # #         medicines = self.medicines_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # # # # #         if not patient_id or not diagnosis or not medicines:
# # # # # # # # # # # # # # #             messagebox.showerror("Error", "All fields are required")
# # # # # # # # # # # # # # #             return
# # # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # # #             patient_id = int(patient_id)
# # # # # # # # # # # # # # #         except ValueError:
# # # # # # # # # # # # # # #             messagebox.showerror("Error", "Invalid Patient ID")
# # # # # # # # # # # # # # #             return
# # # # # # # # # # # # # # #         if self.app.db.add_prescription(patient_id, self.app.current_doctor, diagnosis, medicines):
# # # # # # # # # # # # # # #             messagebox.showinfo("Success", "Prescription added successfully")
# # # # # # # # # # # # # # #             self.app.show_dashboard()

# # # # # # # # # # # # # # # # View Patients Screen Class (Updated for Age)
# # # # # # # # # # # # # # # class ViewPatientsScreen:
# # # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Patient List", font=("Roboto", 20, "bold"), text_color="#2B2D42").pack(pady=20)
# # # # # # # # # # # # # # #         self.search_entry = ctk.CTkEntry(self.frame, width=200, font=("Roboto", 14), placeholder_text="Search by Name")
# # # # # # # # # # # # # # #         self.search_entry.pack(pady=5)
# # # # # # # # # # # # # # #         self.search_entry.bind("<KeyRelease>", self.search_patients)
# # # # # # # # # # # # # # #         self.tree = ttk.Treeview(self.frame, columns=("ID", "Name", "Age", "Gender", "Contact"), show="headings")
# # # # # # # # # # # # # # #         self.tree.heading("ID", text="ID")
# # # # # # # # # # # # # # #         self.tree.heading("Name", text="Name")
# # # # # # # # # # # # # # #         self.tree.heading("Age", text="Age")
# # # # # # # # # # # # # # #         self.tree.heading("Gender", text="Gender")
# # # # # # # # # # # # # # #         self.tree.heading("Contact", text="Contact")
# # # # # # # # # # # # # # #         self.tree.column("ID", width=50)
# # # # # # # # # # # # # # #         self.tree.column("Name", width=150)
# # # # # # # # # # # # # # #         self.tree.column("Age", width=80)
# # # # # # # # # # # # # # #         self.tree.column("Gender", width=80)
# # # # # # # # # # # # # # #         self.tree.column("Contact", width=120)
# # # # # # # # # # # # # # #         self.tree.pack(pady=10, fill="both", expand=True)
# # # # # # # # # # # # # # #         self.tree.bind("<Double-1>", self.on_double_click)
# # # # # # # # # # # # # # #         self.load_patients()
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_dashboard).pack(pady=10)

# # # # # # # # # # # # # # #     def search_patients(self, event):
# # # # # # # # # # # # # # #         search_query = self.search_entry.get()
# # # # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # # # #         patients = self.app.db.get_patients(search_query)
# # # # # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # # # # #             self.tree.insert("", "end", values=patient)

# # # # # # # # # # # # # # #     def load_patients(self):
# # # # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # # # #         patients = self.app.db.get_patients()
# # # # # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # # # # #             self.tree.insert("", "end", values=patient)

# # # # # # # # # # # # # # #     def on_double_click(self, event):
# # # # # # # # # # # # # # #         item = self.tree.selection()[0]
# # # # # # # # # # # # # # #         patient_id = self.tree.item(item, "values")[0]
# # # # # # # # # # # # # # #         self.app.show_edit_patient(int(patient_id))

# # # # # # # # # # # # # # # # View Prescriptions Screen Class (Updated for Medicines)
# # # # # # # # # # # # # # # class ViewPrescriptionsScreen:
# # # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Prescription List", font=("Roboto", 20, "bold"), text_color="#2B2D42").pack(pady=20)
# # # # # # # # # # # # # # #         self.search_entry = ctk.CTkEntry(self.frame, width=200, font=("Roboto", 14), placeholder_text="Search by Patient Name")
# # # # # # # # # # # # # # #         self.search_entry.pack(pady=5)
# # # # # # # # # # # # # # #         self.search_entry.bind("<KeyRelease>", self.search_prescriptions)
# # # # # # # # # # # # # # #         self.tree = ttk.Treeview(self.frame, columns=("ID", "Date", "Patient", "Diagnosis", "Medicines", "Status"), show="headings")
# # # # # # # # # # # # # # #         self.tree.heading("ID", text="ID")
# # # # # # # # # # # # # # #         self.tree.heading("Date", text="Date")
# # # # # # # # # # # # # # #         self.tree.heading("Patient", text="Patient Name")
# # # # # # # # # # # # # # #         self.tree.heading("Diagnosis", text="Diagnosis")
# # # # # # # # # # # # # # #         self.tree.heading("Medicines", text="Medicines")
# # # # # # # # # # # # # # #         self.tree.heading("Status", text="Status")
# # # # # # # # # # # # # # #         self.tree.column("ID", width=50)
# # # # # # # # # # # # # # #         self.tree.column("Date", width=100)
# # # # # # # # # # # # # # #         self.tree.column("Patient", width=150)
# # # # # # # # # # # # # # #         self.tree.column("Diagnosis", width=200)
# # # # # # # # # # # # # # #         self.tree.column("Medicines", width=200)
# # # # # # # # # # # # # # #         self.tree.column("Status", width=100)
# # # # # # # # # # # # # # #         self.tree.pack(pady=10, fill="both", expand=True)
# # # # # # # # # # # # # # #         self.load_prescriptions()
# # # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_dashboard).pack(pady=10)

# # # # # # # # # # # # # # #     def search_prescriptions(self, event):
# # # # # # # # # # # # # # #         search_query = self.search_entry.get()
# # # # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # # # #         prescriptions = self.app.db.get_prescriptions(search_query)
# # # # # # # # # # # # # # #         for prescription in prescriptions:
# # # # # # # # # # # # # # #             self.tree.insert("", "end", values=prescription)

# # # # # # # # # # # # # # #     def load_prescriptions(self):
# # # # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # # # #         prescriptions = self.app.db.get_prescriptions()
# # # # # # # # # # # # # # #         for prescription in prescriptions:
# # # # # # # # # # # # # # #             self.tree.insert("", "end", values=prescription)

# # # # # # # # # # # # # # # if __name__ == "__main__":
# # # # # # # # # # # # # # #     root = ctk.CTk()
# # # # # # # # # # # # # # #     app = PrescriptionApp(root)
# # # # # # # # # # # # # # #     root.mainloop()



# # # # # # # # # # # # # # import customtkinter as ctk
# # # # # # # # # # # # # # from tkinter import messagebox, ttk
# # # # # # # # # # # # # # import pyodbc
# # # # # # # # # # # # # # from datetime import datetime

# # # # # # # # # # # # # # # Database Handler Class
# # # # # # # # # # # # # # class DatabaseHandler:
# # # # # # # # # # # # # #     def __init__(self):
# # # # # # # # # # # # # #         self.conn_str = (
# # # # # # # # # # # # # #             "DRIVER={ODBC Driver 17 for SQL Server};"
# # # # # # # # # # # # # #             "SERVER=localhost;"  # Update to localhost\\SQLEXPRESS if needed
# # # # # # # # # # # # # #             "DATABASE=MedicalPrescriptionDB;"
# # # # # # # # # # # # # #             "Trusted_Connection=yes;"
# # # # # # # # # # # # # #         )

# # # # # # # # # # # # # #     def connect(self):
# # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # #             conn = pyodbc.connect(self.conn_str)
# # # # # # # # # # # # # #             return conn, conn.cursor()
# # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Connection failed: {e}")
# # # # # # # # # # # # # #             return None, None

# # # # # # # # # # # # # #     def authenticate_doctor(self, username, password):
# # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # #             return None
# # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # #             cursor.execute("SELECT DoctorID FROM Doctors WHERE Username = ? AND Password = ?", (username, password))
# # # # # # # # # # # # # #             result = cursor.fetchone()
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return result[0] if result else None
# # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Login error: {e}")
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return None

# # # # # # # # # # # # # #     def add_patient(self, name, age, gender, contact, medical_history):
# # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # #             return False
# # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # #             cursor.execute(
# # # # # # # # # # # # # #                 """
# # # # # # # # # # # # # #                 INSERT INTO Patients (Name, Age, Gender, Contact, MedicalHistory)
# # # # # # # # # # # # # #                 VALUES (?, ?, ?, ?, ?)
# # # # # # # # # # # # # #                 """,
# # # # # # # # # # # # # #                 (name, age, gender, contact, medical_history)
# # # # # # # # # # # # # #             )
# # # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return True
# # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error adding patient: {e}")
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return False

# # # # # # # # # # # # # #     def update_patient(self, patient_id, name, age, gender, contact, medical_history):
# # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # #             return False
# # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # #             cursor.execute(
# # # # # # # # # # # # # #                 """
# # # # # # # # # # # # # #                 UPDATE Patients
# # # # # # # # # # # # # #                 SET Name = ?, Age = ?, Gender = ?, Contact = ?, MedicalHistory = ?
# # # # # # # # # # # # # #                 WHERE PatientID = ?
# # # # # # # # # # # # # #                 """,
# # # # # # # # # # # # # #                 (name, age, gender, contact, medical_history, patient_id)
# # # # # # # # # # # # # #             )
# # # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return True
# # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error updating patient: {e}")
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return False

# # # # # # # # # # # # # #     def delete_patient(self, patient_id):
# # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # #             return False
# # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # #             cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
# # # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return True
# # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error deleting patient: {e}")
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return False

# # # # # # # # # # # # # #     def get_patients(self, search_query=None):
# # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # #             return []
# # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # #             if search_query:
# # # # # # # # # # # # # #                 cursor.execute("SELECT PatientID, Name, Age, Gender, Contact FROM Patients WHERE Name LIKE ?", ('%' + search_query + '%',))
# # # # # # # # # # # # # #             else:
# # # # # # # # # # # # # #                 cursor.execute("SELECT PatientID, Name, Age, Gender, Contact FROM Patients")
# # # # # # # # # # # # # #             patients = cursor.fetchall()
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return patients
# # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error fetching patients: {e}")
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return []

# # # # # # # # # # # # # #     def add_prescription(self, patient_id, doctor_id, diagnosis, medicines):
# # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # #             return False
# # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # #             cursor.execute("SELECT PatientID FROM Patients WHERE PatientID = ?", (patient_id,))
# # # # # # # # # # # # # #             if not cursor.fetchone():
# # # # # # # # # # # # # #                 messagebox.showerror("Error", "Patient not found")
# # # # # # # # # # # # # #                 conn.close()
# # # # # # # # # # # # # #                 return False
# # # # # # # # # # # # # #             date = datetime.now().strftime("%Y-%m-%d")
# # # # # # # # # # # # # #             cursor.execute(
# # # # # # # # # # # # # #                 """
# # # # # # # # # # # # # #                 INSERT INTO Prescriptions (PatientID, DoctorID, PrescriptionDate, Diagnosis, Medicines, Status)
# # # # # # # # # # # # # #                 VALUES (?, ?, ?, ?, ?, ?)
# # # # # # # # # # # # # #                 """,
# # # # # # # # # # # # # #                 (patient_id, doctor_id, date, diagnosis, medicines, 'Active')
# # # # # # # # # # # # # #             )
# # # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return True
# # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error adding prescription: {e}")
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return False

# # # # # # # # # # # # # #     def get_prescriptions(self, search_query=None):
# # # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # # #             return []
# # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # #             if search_query:
# # # # # # # # # # # # # #                 cursor.execute("""
# # # # # # # # # # # # # #                     SELECT p.PrescriptionID, p.PrescriptionDate, p.Diagnosis, p.Medicines, p.Status, pt.Name
# # # # # # # # # # # # # #                     FROM Prescriptions p
# # # # # # # # # # # # # #                     JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # # # # # # #                     WHERE pt.Name LIKE ?
# # # # # # # # # # # # # #                     """, ('%' + search_query + '%',))
# # # # # # # # # # # # # #             else:
# # # # # # # # # # # # # #                 cursor.execute("""
# # # # # # # # # # # # # #                     SELECT p.PrescriptionID, p.PrescriptionDate, p.Diagnosis, p.Medicines, p.Status, pt.Name
# # # # # # # # # # # # # #                     FROM Prescriptions p
# # # # # # # # # # # # # #                     JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # # # # # # #                 """)
# # # # # # # # # # # # # #             prescriptions = cursor.fetchall()
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return prescriptions
# # # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error fetching prescriptions: {e}")
# # # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # # #             return []

# # # # # # # # # # # # # # # Main Application Class
# # # # # # # # # # # # # # class PrescriptionApp:
# # # # # # # # # # # # # #     def __init__(self, root):
# # # # # # # # # # # # # #         self.root = root
# # # # # # # # # # # # # #         self.root.title("Digital Prescription System")
# # # # # # # # # # # # # #         self.root.geometry("800x600")
# # # # # # # # # # # # # #         ctk.set_appearance_mode("light")
# # # # # # # # # # # # # #         ctk.set_default_color_theme("blue")
# # # # # # # # # # # # # #         self.db = DatabaseHandler()
# # # # # # # # # # # # # #         self.current_doctor = None
# # # # # # # # # # # # # #         self.show_login_screen()

# # # # # # # # # # # # # #     def clear_screen(self):
# # # # # # # # # # # # # #         for widget in self.root.winfo_children():
# # # # # # # # # # # # # #             widget.destroy()

# # # # # # # # # # # # # #     def show_login_screen(self):
# # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # #         LoginScreen(self)

# # # # # # # # # # # # # #     def show_dashboard(self):
# # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # #         DashboardScreen(self)

# # # # # # # # # # # # # #     def show_add_patient(self):
# # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # #         AddPatientScreen(self)

# # # # # # # # # # # # # #     def show_edit_patient(self, patient_id):
# # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # #         EditPatientScreen(self, patient_id)

# # # # # # # # # # # # # #     def show_add_prescription(self):
# # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # #         AddPrescriptionScreen(self)

# # # # # # # # # # # # # #     def show_view_patients(self):
# # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # #         ViewPatientsScreen(self)

# # # # # # # # # # # # # #     def show_view_prescriptions(self):
# # # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # # #         ViewPrescriptionsScreen(self)

# # # # # # # # # # # # # # # Login Screen Class
# # # # # # # # # # # # # # class LoginScreen:
# # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Digital Prescription System", font=("jokerman", 40, "bold"), text_color="#2B2D42").pack(pady=30)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Username:", font=("Roboto", 14)).pack(pady=8)
# # # # # # # # # # # # # #         self.username_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # #         self.username_entry.pack(pady=5)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Password:", font=("Roboto", 14)).pack(pady=8)
# # # # # # # # # # # # # #         self.password_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14), show="*")
# # # # # # # # # # # # # #         self.password_entry.pack(pady=5)
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Login", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.login).pack(pady=20)

# # # # # # # # # # # # # #     def login(self):
# # # # # # # # # # # # # #         username = self.username_entry.get()
# # # # # # # # # # # # # #         password = self.password_entry.get()
# # # # # # # # # # # # # #         if not username or not password:
# # # # # # # # # # # # # #             messagebox.showerror("Error", "Please enter username and password")
# # # # # # # # # # # # # #             return
# # # # # # # # # # # # # #         doctor_id = self.app.db.authenticate_doctor(username, password)
# # # # # # # # # # # # # #         if doctor_id:
# # # # # # # # # # # # # #             self.app.current_doctor = doctor_id
# # # # # # # # # # # # # #             self.app.show_dashboard()
# # # # # # # # # # # # # #         else:
# # # # # # # # # # # # # #             messagebox.showerror("Error", "Invalid username or password")

# # # # # # # # # # # # # # # Dashboard Screen Class
# # # # # # # # # # # # # # class DashboardScreen:
# # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Welcome, Doctor!", font=("Roboto", 40, "bold"), text_color="#2B2D42").pack(pady=30)
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Add Patient", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.app.show_add_patient).pack(pady=10)
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Add Prescription", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.app.show_add_prescription).pack(pady=10)
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="View Patients", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.app.show_view_patients).pack(pady=10)
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="View Prescriptions", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.app.show_view_prescriptions).pack(pady=10)
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Logout", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_login_screen).pack(pady=10)

# # # # # # # # # # # # # # # Add Patient Screen Class
# # # # # # # # # # # # # # class AddPatientScreen:
# # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Add New Patient", font=("Roboto", 20, "bold"), text_color="#2B2D42").pack(pady=20)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Name:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #         self.name_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # #         self.name_entry.pack(pady=5)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Age:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #         self.age_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # #         self.age_entry.pack(pady=5)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Gender:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #         self.gender_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # #         self.gender_entry.pack(pady=5)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Contact:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #         self.contact_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # #         self.contact_entry.pack(pady=5)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Medical History:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #         self.history_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))
# # # # # # # # # # # # # #         self.history_entry.pack(pady=5)
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Save Patient", fg_color="#2ECC71", hover_color="#27AE60", font=("Roboto", 14, "bold"), command=self.save_patient).pack(pady=10)
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_dashboard).pack(pady=10)

# # # # # # # # # # # # # #     def save_patient(self):
# # # # # # # # # # # # # #         name = self.name_entry.get()
# # # # # # # # # # # # # #         age = self.age_entry.get()
# # # # # # # # # # # # # #         gender = self.gender_entry.get()
# # # # # # # # # # # # # #         contact = self.contact_entry.get()
# # # # # # # # # # # # # #         medical_history = self.history_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # # # #         if not name:
# # # # # # # # # # # # # #             messagebox.showerror("Error", "Name is required")
# # # # # # # # # # # # # #             return
# # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # #             age = int(age) if age else None
# # # # # # # # # # # # # #         except ValueError:
# # # # # # # # # # # # # #             messagebox.showerror("Error", "Invalid age")
# # # # # # # # # # # # # #             return
# # # # # # # # # # # # # #         if self.app.db.add_patient(name, age, gender, contact, medical_history):
# # # # # # # # # # # # # #             messagebox.showinfo("Success", "Patient added successfully")
# # # # # # # # # # # # # #             self.app.show_dashboard()

# # # # # # # # # # # # # # # Edit Patient Screen Class
# # # # # # # # # # # # # # class EditPatientScreen:
# # # # # # # # # # # # # #     def __init__(self, app, patient_id):
# # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # #         self.patient_id = patient_id
# # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Edit Patient", font=("Roboto", 20, "bold"), text_color="#2B2D42").pack(pady=20)
# # # # # # # # # # # # # #         self.load_patient_data()
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Save Changes", fg_color="#2ECC71", hover_color="#27AE60", font=("Roboto", 14, "bold"), command=self.save_changes).pack(pady=10)
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Delete Patient", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.delete_patient).pack(pady=10)
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_view_patients).pack(pady=10)

# # # # # # # # # # # # # #     def load_patient_data(self):
# # # # # # # # # # # # # #         patients = self.app.db.get_patients()
# # # # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # # # #             if patient[0] == self.patient_id:
# # # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Name:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #                 self.name_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # #                 self.name_entry.insert(0, patient[1])
# # # # # # # # # # # # # #                 self.name_entry.pack(pady=5)
# # # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Age:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #                 self.age_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # #                 self.age_entry.insert(0, patient[2] if patient[2] is not None else "")
# # # # # # # # # # # # # #                 self.age_entry.pack(pady=5)
# # # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Gender:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #                 self.gender_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # #                 self.gender_entry.insert(0, patient[3] if patient[3] is not None else "")
# # # # # # # # # # # # # #                 self.gender_entry.pack(pady=5)
# # # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Contact:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #                 self.contact_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # #                 self.contact_entry.insert(0, patient[4] if patient[4] is not None else "")
# # # # # # # # # # # # # #                 self.contact_entry.pack(pady=5)
# # # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Medical History:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #                 self.history_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))
# # # # # # # # # # # # # #                 self.history_entry.insert("1.0", patient[5] if patient[5] is not None else "N/A")
# # # # # # # # # # # # # #                 self.history_entry.pack(pady=5)
# # # # # # # # # # # # # #                 break

# # # # # # # # # # # # # #     def save_changes(self):
# # # # # # # # # # # # # #         name = self.name_entry.get()
# # # # # # # # # # # # # #         age = self.age_entry.get()
# # # # # # # # # # # # # #         gender = self.gender_entry.get()
# # # # # # # # # # # # # #         contact = self.contact_entry.get()
# # # # # # # # # # # # # #         medical_history = self.history_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # # # #         if not name:
# # # # # # # # # # # # # #             messagebox.showerror("Error", "Name is required")
# # # # # # # # # # # # # #             return
# # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # #             age = int(age) if age else None
# # # # # # # # # # # # # #         except ValueError:
# # # # # # # # # # # # # #             messagebox.showerror("Error", "Invalid age")
# # # # # # # # # # # # # #             return
# # # # # # # # # # # # # #         if self.app.db.update_patient(self.patient_id, name, age, gender, contact, medical_history):
# # # # # # # # # # # # # #             messagebox.showinfo("Success", "Patient updated successfully")
# # # # # # # # # # # # # #             self.app.show_view_patients()

# # # # # # # # # # # # # #     def delete_patient(self):
# # # # # # # # # # # # # #         if messagebox.askyesno("Confirm", "Are you sure you want to delete this patient?"):
# # # # # # # # # # # # # #             if self.app.db.delete_patient(self.patient_id):
# # # # # # # # # # # # # #                 messagebox.showinfo("Success", "Patient deleted successfully")
# # # # # # # # # # # # # #                 self.app.show_view_patients()

# # # # # # # # # # # # # # # Add Prescription Screen Class
# # # # # # # # # # # # # # class AddPrescriptionScreen:
# # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Add Prescription", font=("Roboto", 20, "bold"), text_color="#2B2D42").pack(pady=20)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Patient ID:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #         self.patient_id_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # # #         self.patient_id_entry.pack(pady=5)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Diagnosis:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #         self.diagnosis_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))
# # # # # # # # # # # # # #         self.diagnosis_entry.pack(pady=5)
# # # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Medicines:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # # #         self.medicines_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))
# # # # # # # # # # # # # #         self.medicines_entry.pack(pady=5)
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Save Prescription", fg_color="#2ECC71", hover_color="#27AE60", font=("Roboto", 14, "bold"), command=self.save_prescription).pack(pady=10)
# # # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_dashboard).pack(pady=10)

# # # # # # # # # # # # # #     def save_prescription(self):
# # # # # # # # # # # # # #         patient_id = self.patient_id_entry.get()
# # # # # # # # # # # # # #         diagnosis = self.diagnosis_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # # # #         medicines = self.medicines_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # # # #         if not patient_id or not diagnosis or not medicines:
# # # # # # # # # # # # # #             messagebox.showerror("Error", "All fields are required")
# # # # # # # # # # # # # #             return
# # # # # # # # # # # # # #         try:
# # # # # # # # # # # # # #             patient_id = int(patient_id)
# # # # # # # # # # # # # #         except ValueError:
# # # # # # # # # # # # # #             messagebox.showerror("Error", "Invalid Patient ID")
# # # # # # # # # # # # # #             return
# # # # # # # # # # # # # #         if self.app.db.add_prescription(patient_id, self.app.current_doctor, diagnosis, medicines):
# # # # # # # # # # # # # #             messagebox.showinfo("Success", "Prescription added successfully")
# # # # # # # # # # # # # #             self.app.show_dashboard()

# # # # # # # # # # # # # # # View Patients Screen Class
# # # # # # # # # # # # # # # class ViewPatientsScreen:
# # # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
        
# # # # # # # # # # # # # # #         # Title
# # # # # # # # # # # # # # #         self.title_label = ctk.CTkLabel(self.frame, text="Patient List", font=("Roboto", 20, "bold"), text_color="#2B2D42")
# # # # # # # # # # # # # # #         self.title_label.grid(row=0, column=0, pady=(0, 20), sticky="w")
        
# # # # # # # # # # # # # # #         # Search Bar
# # # # # # # # # # # # # # #         self.search_entry = ctk.CTkEntry(self.frame, width=200, font=("Roboto", 14), placeholder_text="Search by Name")
# # # # # # # # # # # # # # #         self.search_entry.grid(row=1, column=0, pady=(0, 10), sticky="w")
# # # # # # # # # # # # # # #         self.search_entry.bind("<KeyRelease>", self.search_patients)
        
# # # # # # # # # # # # # # #         # Treeview
# # # # # # # # # # # # # # #         self.tree = ttk.Treeview(self.frame, columns=("ID", "Name", "Age", "Gender", "Contact", "Actions"), show="headings")
# # # # # # # # # # # # # # #         self.tree.heading("ID", text="ID")
# # # # # # # # # # # # # # #         self.tree.heading("Name", text="Name")
# # # # # # # # # # # # # # #         self.tree.heading("Age", text="Age")
# # # # # # # # # # # # # # #         self.tree.heading("Gender", text="Gender")
# # # # # # # # # # # # # # #         self.tree.heading("Contact", text="Contact")
# # # # # # # # # # # # # # #         self.tree.heading("Actions", text="Actions")
# # # # # # # # # # # # # # #         self.tree.column("ID", width=50)
# # # # # # # # # # # # # # #         self.tree.column("Name", width=150)
# # # # # # # # # # # # # # #         self.tree.column("Age", width=80)
# # # # # # # # # # # # # # #         self.tree.column("Gender", width=80)
# # # # # # # # # # # # # # #         self.tree.column("Contact", width=120)
# # # # # # # # # # # # # # #         self.tree.column("Actions", width=150)
# # # # # # # # # # # # # # #         self.tree.grid(row=2, column=0, pady=(0, 10), sticky="nsew")
        
# # # # # # # # # # # # # # #         # Configure grid weights
# # # # # # # # # # # # # # #         self.frame.grid_rowconfigure(2, weight=1)
# # # # # # # # # # # # # # #         self.frame.grid_columnconfigure(0, weight=1)
        
# # # # # # # # # # # # # # #         # Load data
# # # # # # # # # # # # # # #         self.load_patients()
        
# # # # # # # # # # # # # # #         # Back Button
# # # # # # # # # # # # # # #         self.back_button = ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # # # #                                        font=("Roboto", 14, "bold"), command=self.app.show_dashboard)
# # # # # # # # # # # # # # #         self.back_button.grid(row=3, column=0, pady=10, sticky="e")

# # # # # # # # # # # # # # #     def search_patients(self, event):
# # # # # # # # # # # # # # #         search_query = self.search_entry.get()
# # # # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # # # #         patients = self.app.db.get_patients(search_query)
# # # # # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # # # # #             item = self.tree.insert("", "end", values=patient + ("",))  # Empty Actions column initially
# # # # # # # # # # # # # # #             update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9", 
# # # # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.update_patient(x))
# # # # # # # # # # # # # # #             delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.delete_patient(x))
# # # # # # # # # # # # # # #             # Place buttons in a frame to avoid overlap
# # # # # # # # # # # # # # #             action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # # # # #             update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # # # #             delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # # # #             self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # # # # #     def load_patients(self):
# # # # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # # # #         patients = self.app.db.get_patients()
# # # # # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # # # # #             item = self.tree.insert("", "end", values=patient + ("",))  # Empty Actions column initially
# # # # # # # # # # # # # # #             update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9", 
# # # # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.update_patient(x))
# # # # # # # # # # # # # # #             delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.delete_patient(x))
# # # # # # # # # # # # # # #             # Place buttons in a frame to avoid overlap
# # # # # # # # # # # # # # #             action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # # # # #             update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # # # #             delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # # # #             self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # # # # #     def update_patient(self, item_id):
# # # # # # # # # # # # # # #         patient_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # # # # #         self.app.show_edit_patient(patient_id)

# # # # # # # # # # # # # # #     def delete_patient(self, item_id):
# # # # # # # # # # # # # # #         patient_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # # # # #         if messagebox.askyesno("Confirm", "Are you sure you want to delete this patient?"):
# # # # # # # # # # # # # # #             if self.app.db.delete_patient(patient_id):
# # # # # # # # # # # # # # #                 messagebox.showinfo("Success", "Patient deleted successfully")
# # # # # # # # # # # # # # #                 self.load_patients()




# # # # # # # # # # # # # # class ViewPatientsScreen:
# # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
        
# # # # # # # # # # # # # #         # Title
# # # # # # # # # # # # # #         self.title_label = ctk.CTkLabel(self.frame, text="Patient List", font=("Roboto", 20, "bold"), text_color="#2B2D42")
# # # # # # # # # # # # # #         self.title_label.grid(row=0, column=0, pady=(0, 20), sticky="w")
        
# # # # # # # # # # # # # #         # Search Bar
# # # # # # # # # # # # # #         self.search_entry = ctk.CTkEntry(self.frame, width=200, font=("Roboto", 14), placeholder_text="Search by Name")
# # # # # # # # # # # # # #         self.search_entry.grid(row=1, column=0, pady=(0, 10), sticky="w")
# # # # # # # # # # # # # #         self.search_entry.bind("<KeyRelease>", self.search_patients)
        
# # # # # # # # # # # # # #         # Treeview
# # # # # # # # # # # # # #         self.tree = ttk.Treeview(self.frame, columns=("ID", "Name", "Age", "Gender", "Contact", "Actions"), show="headings")
# # # # # # # # # # # # # #         self.tree.heading("ID", text="ID")
# # # # # # # # # # # # # #         self.tree.heading("Name", text="Name")
# # # # # # # # # # # # # #         self.tree.heading("Age", text="Age")
# # # # # # # # # # # # # #         self.tree.heading("Gender", text="Gender")
# # # # # # # # # # # # # #         self.tree.heading("Contact", text="Contact")
# # # # # # # # # # # # # #         self.tree.heading("Actions", text="Actions")
# # # # # # # # # # # # # #         self.tree.column("ID", width=50)
# # # # # # # # # # # # # #         self.tree.column("Name", width=150)
# # # # # # # # # # # # # #         self.tree.column("Age", width=80)
# # # # # # # # # # # # # #         self.tree.column("Gender", width=80)
# # # # # # # # # # # # # #         self.tree.column("Contact", width=120)
# # # # # # # # # # # # # #         self.tree.column("Actions", width=150)
# # # # # # # # # # # # # #         self.tree.grid(row=2, column=0, pady=(0, 5), sticky="nsew")
        
# # # # # # # # # # # # # #         # Configure grid weights
# # # # # # # # # # # # # #         self.frame.grid_rowconfigure(2, weight=1)  # Allow Treeview to expand
# # # # # # # # # # # # # #         self.frame.grid_rowconfigure(3, weight=0)  # Fixed row for buttons
# # # # # # # # # # # # # #         self.frame.grid_columnconfigure(0, weight=1)
        
# # # # # # # # # # # # # #         # Load data
# # # # # # # # # # # # # #         self.load_patients()
        
# # # # # # # # # # # # # #         # Back Button
# # # # # # # # # # # # # #         self.back_button = ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # # #                                        font=("Roboto", 14, "bold"), command=self.app.show_dashboard)
# # # # # # # # # # # # # #         self.back_button.grid(row=3, column=0, pady=10, sticky="e")

# # # # # # # # # # # # # #     def search_patients(self, event):
# # # # # # # # # # # # # #         search_query = self.search_entry.get()
# # # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # # #         patients = self.app.db.get_patients(search_query)
# # # # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # # # #             item = self.tree.insert("", "center", values=patient + ("",))  # Empty Actions column initially
# # # # # # # # # # # # # #             update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9", 
# # # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.update_patient(x))
# # # # # # # # # # # # # #             delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.delete_patient(x))
# # # # # # # # # # # # # #             # Place buttons in a frame to avoid overlap
# # # # # # # # # # # # # #             action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # # # #             update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # # #             delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # # #             self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # # # #     def load_patients(self):
# # # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # # #         patients = self.app.db.get_patients()
# # # # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # # # #             item = self.tree.insert("", "end", values=patient + ("",))  # Empty Actions column initially
# # # # # # # # # # # # # #             update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9", 
# # # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.update_patient(x))
# # # # # # # # # # # # # #             delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.delete_patient(x))
# # # # # # # # # # # # # #             # Place buttons in a frame to avoid overlap
# # # # # # # # # # # # # #             action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # # # #             update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # # #             delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # # #             self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # # # #     def update_patient(self, item_id):
# # # # # # # # # # # # # #         patient_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # # # #         self.app.show_edit_patient(patient_id)

# # # # # # # # # # # # # #     def delete_patient(self, item_id):
# # # # # # # # # # # # # #         patient_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # # # #         if messagebox.askyesno("Confirm", "Are you sure you want to delete this patient?"):
# # # # # # # # # # # # # #             if self.app.db.delete_patient(patient_id):
# # # # # # # # # # # # # #                 messagebox.showinfo("Success", "Patient deleted successfully")
# # # # # # # # # # # # # #                 self.load_patients()
# # # # # # # # # # # # # # # View Prescriptions Screen Class
# # # # # # # # # # # # # # class ViewPrescriptionsScreen:
# # # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
        
# # # # # # # # # # # # # #         # Title
# # # # # # # # # # # # # #         self.title_label = ctk.CTkLabel(self.frame, text="Prescription List", font=("Roboto", 20, "bold"), text_color="#2B2D42")
# # # # # # # # # # # # # #         self.title_label.grid(row=0, column=0, pady=(0, 20), sticky="w")
        
# # # # # # # # # # # # # #         # Search Bar
# # # # # # # # # # # # # #         self.search_entry = ctk.CTkEntry(self.frame, width=200, font=("Roboto", 14), placeholder_text="Search by Patient Name")
# # # # # # # # # # # # # #         self.search_entry.grid(row=1, column=0, pady=(0, 10), sticky="w")
# # # # # # # # # # # # # #         self.search_entry.bind("<KeyRelease>", self.search_prescriptions)
        
# # # # # # # # # # # # # #         # Treeview
# # # # # # # # # # # # # #         self.tree = ttk.Treeview(self.frame, columns=("ID", "Date", "Patient", "Diagnosis", "Medicines", "Status", "Actions"), show="headings")
# # # # # # # # # # # # # #         self.tree.heading("ID", text="ID")
# # # # # # # # # # # # # #         self.tree.heading("Date", text="Date")
# # # # # # # # # # # # # #         self.tree.heading("Patient", text="Patient Name")
# # # # # # # # # # # # # #         self.tree.heading("Diagnosis", text="Diagnosis")
# # # # # # # # # # # # # #         self.tree.heading("Medicines", text="Medicines")
# # # # # # # # # # # # # #         self.tree.heading("Status", text="Status")
# # # # # # # # # # # # # #         self.tree.heading("Actions", text="Actions")
# # # # # # # # # # # # # #         self.tree.column("ID", width=50)
# # # # # # # # # # # # # #         self.tree.column("Date", width=100)
# # # # # # # # # # # # # #         self.tree.column("Patient", width=150)
# # # # # # # # # # # # # #         self.tree.column("Diagnosis", width=200)
# # # # # # # # # # # # # #         self.tree.column("Medicines", width=200)
# # # # # # # # # # # # # #         self.tree.column("Status", width=100)
# # # # # # # # # # # # # #         self.tree.column("Actions", width=150)
# # # # # # # # # # # # # #         self.tree.grid(row=2, column=0, pady=(0, 10), sticky="nsew")
        
# # # # # # # # # # # # # #         # Configure grid weights
# # # # # # # # # # # # # #         self.frame.grid_rowconfigure(2, weight=1)
# # # # # # # # # # # # # #         self.frame.grid_columnconfigure(0, weight=1)
        
# # # # # # # # # # # # # #         # Load data
# # # # # # # # # # # # # #         self.load_prescriptions()
        
# # # # # # # # # # # # # #         # Back Button
# # # # # # # # # # # # # #         self.back_button = ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # # #                                        font=("Roboto", 14, "bold"), command=self.app.show_dashboard)
# # # # # # # # # # # # # #         self.back_button.grid(row=3, column=0, pady=10, sticky="e")

# # # # # # # # # # # # # #     def search_prescriptions(self, event):
# # # # # # # # # # # # # #         search_query = self.search_entry.get()
# # # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # # #         prescriptions = self.app.db.get_prescriptions(search_query)
# # # # # # # # # # # # # #         for prescription in prescriptions:
# # # # # # # # # # # # # #             item = self.tree.insert("", "end", values=prescription + ("",))  # Empty Actions column initially
# # # # # # # # # # # # # #             update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9", 
# # # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.update_prescription(x))
# # # # # # # # # # # # # #             delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.delete_prescription(x))
# # # # # # # # # # # # # #             # Place buttons in a frame to avoid overlap
# # # # # # # # # # # # # #             action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # # # #             update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # # #             delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # # #             self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # # # #     def load_prescriptions(self):
# # # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # # #         prescriptions = self.app.db.get_prescriptions()
# # # # # # # # # # # # # #         for prescription in prescriptions:
# # # # # # # # # # # # # #             item = self.tree.insert("", "end", values=prescription + ("",))  # Empty Actions column initially
# # # # # # # # # # # # # #             update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9", 
# # # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.update_prescription(x))
# # # # # # # # # # # # # #             delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.delete_prescription(x))
# # # # # # # # # # # # # #             # Place buttons in a frame to avoid overlap
# # # # # # # # # # # # # #             action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # # # #             update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # # #             delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # # #             self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # # # #     def update_prescription(self, item_id):
# # # # # # # # # # # # # #         prescription_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # # # #         self.app.show_add_prescription()  # Reuse AddPrescriptionScreen for simplicity

# # # # # # # # # # # # # #     def delete_prescription(self, item_id):
# # # # # # # # # # # # # #         prescription_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # # # #         if messagebox.askyesno("Confirm", "Are you sure you want to delete this prescription?"):
# # # # # # # # # # # # # #             conn, cursor = self.app.db.connect()
# # # # # # # # # # # # # #             if conn:
# # # # # # # # # # # # # #                 try:
# # # # # # # # # # # # # #                     cursor.execute("DELETE FROM Prescriptions WHERE PrescriptionID = ?", (prescription_id,))
# # # # # # # # # # # # # #                     conn.commit()
# # # # # # # # # # # # # #                     messagebox.showinfo("Success", "Prescription deleted successfully")
# # # # # # # # # # # # # #                     self.load_prescriptions()
# # # # # # # # # # # # # #                 except pyodbc.Error as e:
# # # # # # # # # # # # # #                     messagebox.showerror("Database Error", f"Error deleting prescription: {e}")
# # # # # # # # # # # # # #                 finally:
# # # # # # # # # # # # # #                     conn.close()
# # # # # # # # # # # # # # if __name__ == "__main__":
# # # # # # # # # # # # # #     root = ctk.CTk()
# # # # # # # # # # # # # #     app = PrescriptionApp(root)
# # # # # # # # # # # # # #     root.mainloop()





# # # # # # # # # # # # # import customtkinter as ctk
# # # # # # # # # # # # # from tkinter import messagebox, ttk
# # # # # # # # # # # # # import pyodbc
# # # # # # # # # # # # # from datetime import datetime

# # # # # # # # # # # # # # Database Handler Class
# # # # # # # # # # # # # class DatabaseHandler:
# # # # # # # # # # # # #     def __init__(self):
# # # # # # # # # # # # #         self.conn_str = (
# # # # # # # # # # # # #             "DRIVER={ODBC Driver 17 for SQL Server};"
# # # # # # # # # # # # #             "SERVER=localhost;"  # Update to localhost\\SQLEXPRESS if needed
# # # # # # # # # # # # #             "DATABASE=MedicalPrescriptionDB;"
# # # # # # # # # # # # #             "Trusted_Connection=yes;"
# # # # # # # # # # # # #         )

# # # # # # # # # # # # #     def connect(self):
# # # # # # # # # # # # #         try:
# # # # # # # # # # # # #             conn = pyodbc.connect(self.conn_str)
# # # # # # # # # # # # #             return conn, conn.cursor()
# # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Connection failed: {e}")
# # # # # # # # # # # # #             return None, None

# # # # # # # # # # # # #     def authenticate_doctor(self, username, password):
# # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # #             return None
# # # # # # # # # # # # #         try:
# # # # # # # # # # # # #             cursor.execute("SELECT DoctorID FROM Doctors WHERE Username = ? AND Password = ?", (username, password))
# # # # # # # # # # # # #             result = cursor.fetchone()
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return result[0] if result else None
# # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Login error: {e}")
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return None

# # # # # # # # # # # # #     def add_patient(self, name, age, gender, contact, medical_history):
# # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # #             return False
# # # # # # # # # # # # #         try:
# # # # # # # # # # # # #             cursor.execute(
# # # # # # # # # # # # #                 """
# # # # # # # # # # # # #                 INSERT INTO Patients (Name, Age, Gender, Contact, MedicalHistory)
# # # # # # # # # # # # #                 VALUES (?, ?, ?, ?, ?)
# # # # # # # # # # # # #                 """,
# # # # # # # # # # # # #                 (name, age, gender, contact, medical_history)
# # # # # # # # # # # # #             )
# # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return True
# # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error adding patient: {e}")
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return False

# # # # # # # # # # # # #     def update_patient(self, patient_id, name, age, gender, contact, medical_history):
# # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # #             return False
# # # # # # # # # # # # #         try:
# # # # # # # # # # # # #             cursor.execute(
# # # # # # # # # # # # #                 """
# # # # # # # # # # # # #                 UPDATE Patients
# # # # # # # # # # # # #                 SET Name = ?, Age = ?, Gender = ?, Contact = ?, MedicalHistory = ?
# # # # # # # # # # # # #                 WHERE PatientID = ?
# # # # # # # # # # # # #                 """,
# # # # # # # # # # # # #                 (name, age, gender, contact, medical_history, patient_id)
# # # # # # # # # # # # #             )
# # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return True
# # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error updating patient: {e}")
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return False

# # # # # # # # # # # # #     def delete_patient(self, patient_id):
# # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # #             return False
# # # # # # # # # # # # #         try:
# # # # # # # # # # # # #             cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
# # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return True
# # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error deleting patient: {e}")
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return False

# # # # # # # # # # # # #     def get_patients(self, search_query=None):
# # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # #             return []
# # # # # # # # # # # # #         try:
# # # # # # # # # # # # #             if search_query:
# # # # # # # # # # # # #                 cursor.execute("SELECT PatientID, Name, Age, Gender, Contact FROM Patients WHERE Name LIKE ?", ('%' + search_query + '%',))
# # # # # # # # # # # # #             else:
# # # # # # # # # # # # #                 cursor.execute("SELECT PatientID, Name, Age, Gender, Contact FROM Patients")
# # # # # # # # # # # # #             patients = cursor.fetchall()
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return patients
# # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error fetching patients: {e}")
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return []

# # # # # # # # # # # # #     def add_prescription(self, patient_id, doctor_id, diagnosis, medicines):
# # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # #             return False
# # # # # # # # # # # # #         try:
# # # # # # # # # # # # #             cursor.execute("SELECT PatientID FROM Patients WHERE PatientID = ?", (patient_id,))
# # # # # # # # # # # # #             if not cursor.fetchone():
# # # # # # # # # # # # #                 messagebox.showerror("Error", "Patient not found")
# # # # # # # # # # # # #                 conn.close()
# # # # # # # # # # # # #                 return False
# # # # # # # # # # # # #             date = datetime.now().strftime("%Y-%m-%d")
# # # # # # # # # # # # #             cursor.execute(
# # # # # # # # # # # # #                 """
# # # # # # # # # # # # #                 INSERT INTO Prescriptions (PatientID, DoctorID, PrescriptionDate, Diagnosis, Medicines, Status)
# # # # # # # # # # # # #                 VALUES (?, ?, ?, ?, ?, ?)
# # # # # # # # # # # # #                 """,
# # # # # # # # # # # # #                 (patient_id, doctor_id, date, diagnosis, medicines, 'Active')
# # # # # # # # # # # # #             )
# # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return True
# # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error adding prescription: {e}")
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return False

# # # # # # # # # # # # #     def delete_prescription(self, prescription_id):
# # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # #             return False
# # # # # # # # # # # # #         try:
# # # # # # # # # # # # #             cursor.execute("DELETE FROM Prescriptions WHERE PrescriptionID = ?", (prescription_id,))
# # # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return True
# # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error deleting prescription: {e}")
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return False

# # # # # # # # # # # # #     def get_prescriptions(self, search_query=None):
# # # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # # #         if not conn:
# # # # # # # # # # # # #             return []
# # # # # # # # # # # # #         try:
# # # # # # # # # # # # #             if search_query:
# # # # # # # # # # # # #                 cursor.execute("""
# # # # # # # # # # # # #                     SELECT p.PrescriptionID, p.PrescriptionDate, p.Diagnosis, p.Medicines, p.Status, pt.Name
# # # # # # # # # # # # #                     FROM Prescriptions p
# # # # # # # # # # # # #                     JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # # # # # #                     WHERE pt.Name LIKE ?
# # # # # # # # # # # # #                     """, ('%' + search_query + '%',))
# # # # # # # # # # # # #             else:
# # # # # # # # # # # # #                 cursor.execute("""
# # # # # # # # # # # # #                     SELECT p.PrescriptionID, p.PrescriptionDate, p.Diagnosis, p.Medicines, p.Status, pt.Name
# # # # # # # # # # # # #                     FROM Prescriptions p
# # # # # # # # # # # # #                     JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # # # # # #                 """)
# # # # # # # # # # # # #             prescriptions = cursor.fetchall()
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return prescriptions
# # # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error fetching prescriptions: {e}")
# # # # # # # # # # # # #             conn.close()
# # # # # # # # # # # # #             return []

# # # # # # # # # # # # # # Main Application Class
# # # # # # # # # # # # # class PrescriptionApp:
# # # # # # # # # # # # #     def __init__(self, root):
# # # # # # # # # # # # #         self.root = root
# # # # # # # # # # # # #         self.root.title("Digital Prescription System")
# # # # # # # # # # # # #         self.root.geometry("800x600")
# # # # # # # # # # # # #         ctk.set_appearance_mode("light")
# # # # # # # # # # # # #         ctk.set_default_color_theme("blue")
# # # # # # # # # # # # #         self.db = DatabaseHandler()
# # # # # # # # # # # # #         self.current_doctor = None
# # # # # # # # # # # # #         self.show_login_screen()

# # # # # # # # # # # # #     def clear_screen(self):
# # # # # # # # # # # # #         for widget in self.root.winfo_children():
# # # # # # # # # # # # #             widget.destroy()

# # # # # # # # # # # # #     def show_login_screen(self):
# # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # #         LoginScreen(self)

# # # # # # # # # # # # #     def show_dashboard(self):
# # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # #         DashboardScreen(self)

# # # # # # # # # # # # #     def show_add_patient(self):
# # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # #         AddPatientScreen(self)

# # # # # # # # # # # # #     def show_edit_patient(self, patient_id):
# # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # #         EditPatientScreen(self, patient_id)

# # # # # # # # # # # # #     def show_add_prescription(self):
# # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # #         AddPrescriptionScreen(self)

# # # # # # # # # # # # #     def show_view_patients(self):
# # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # #         ViewPatientsScreen(self)

# # # # # # # # # # # # #     def show_view_prescriptions(self):
# # # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # # #         ViewPrescriptionsScreen(self)

# # # # # # # # # # # # # # Login Screen Class
# # # # # # # # # # # # # class LoginScreen:
# # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Digital Prescription System", font=("jokerman", 40, "bold"), text_color="#2B2D42").pack(pady=30)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Username:", font=("Roboto", 14)).pack(pady=8)
# # # # # # # # # # # # #         self.username_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # #         self.username_entry.pack(pady=5)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Password:", font=("Roboto", 14)).pack(pady=8)
# # # # # # # # # # # # #         self.password_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14), show="*")
# # # # # # # # # # # # #         self.password_entry.pack(pady=5)
# # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Login", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.login).pack(pady=20)

# # # # # # # # # # # # #     def login(self):
# # # # # # # # # # # # #         username = self.username_entry.get()
# # # # # # # # # # # # #         password = self.password_entry.get()
# # # # # # # # # # # # #         if not username or not password:
# # # # # # # # # # # # #             messagebox.showerror("Error", "Please enter username and password")
# # # # # # # # # # # # #             return
# # # # # # # # # # # # #         doctor_id = self.app.db.authenticate_doctor(username, password)
# # # # # # # # # # # # #         if doctor_id:
# # # # # # # # # # # # #             self.app.current_doctor = doctor_id
# # # # # # # # # # # # #             self.app.show_dashboard()
# # # # # # # # # # # # #         else:
# # # # # # # # # # # # #             messagebox.showerror("Error", "Invalid username or password")

# # # # # # # # # # # # # # Dashboard Screen Class
# # # # # # # # # # # # # class DashboardScreen:
# # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Welcome, Doctor!", font=("Roboto", 40, "bold"), text_color="#2B2D42").pack(pady=30)
# # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Add Patient", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.app.show_add_patient).pack(pady=10)
# # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Add Prescription", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.app.show_add_prescription).pack(pady=10)
# # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="View Patients", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.app.show_view_patients).pack(pady=10)
# # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="View Prescriptions", fg_color="#3498DB", hover_color="#2980B9", font=("Roboto", 14, "bold"), command=self.app.show_view_prescriptions).pack(pady=10)
# # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Logout", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_login_screen).pack(pady=10)

# # # # # # # # # # # # # # Add Patient Screen Class
# # # # # # # # # # # # # class AddPatientScreen:
# # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Add New Patient", font=("Roboto", 20, "bold"), text_color="#2B2D42").pack(pady=20)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Name:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #         self.name_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # #         self.name_entry.pack(pady=5)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Age:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #         self.age_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # #         self.age_entry.pack(pady=5)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Gender:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #         self.gender_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # #         self.gender_entry.pack(pady=5)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Contact:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #         self.contact_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # #         self.contact_entry.pack(pady=5)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Medical History:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #         self.history_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))
# # # # # # # # # # # # #         self.history_entry.pack(pady=5)
# # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Save Patient", fg_color="#2ECC71", hover_color="#27AE60", font=("Roboto", 14, "bold"), command=self.save_patient).pack(pady=10)
# # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_dashboard).pack(pady=10)

# # # # # # # # # # # # #     def save_patient(self):
# # # # # # # # # # # # #         name = self.name_entry.get()
# # # # # # # # # # # # #         age = self.age_entry.get()
# # # # # # # # # # # # #         gender = self.gender_entry.get()
# # # # # # # # # # # # #         contact = self.contact_entry.get()
# # # # # # # # # # # # #         medical_history = self.history_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # # #         if not name:
# # # # # # # # # # # # #             messagebox.showerror("Error", "Name is required")
# # # # # # # # # # # # #             return
# # # # # # # # # # # # #         try:
# # # # # # # # # # # # #             age = int(age) if age else None
# # # # # # # # # # # # #         except ValueError:
# # # # # # # # # # # # #             messagebox.showerror("Error", "Invalid age")
# # # # # # # # # # # # #             return
# # # # # # # # # # # # #         if self.app.db.add_patient(name, age, gender, contact, medical_history):
# # # # # # # # # # # # #             messagebox.showinfo("Success", "Patient added successfully")
# # # # # # # # # # # # #             self.app.show_dashboard()

# # # # # # # # # # # # # # Edit Patient Screen Class
# # # # # # # # # # # # # class EditPatientScreen:
# # # # # # # # # # # # #     def __init__(self, app, patient_id):
# # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # #         self.patient_id = patient_id
# # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Edit Patient", font=("Roboto", 20, "bold"), text_color="#2B2D42").pack(pady=20)
# # # # # # # # # # # # #         self.load_patient_data()
# # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Save Changes", fg_color="#2ECC71", hover_color="#27AE60", font=("Roboto", 14, "bold"), command=self.save_changes).pack(pady=10)
# # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_view_patients).pack(pady=10)

# # # # # # # # # # # # #     def load_patient_data(self):
# # # # # # # # # # # # #         patients = self.app.db.get_patients()
# # # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # # #             if patient[0] == self.patient_id:
# # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Name:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #                 self.name_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # #                 self.name_entry.insert(0, patient[1])
# # # # # # # # # # # # #                 self.name_entry.pack(pady=5)
# # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Age:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #                 self.age_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # #                 self.age_entry.insert(0, patient[2] if patient[2] is not None else "")
# # # # # # # # # # # # #                 self.age_entry.pack(pady=5)
# # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Gender:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #                 self.gender_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # #                 self.gender_entry.insert(0, patient[3] if patient[3] is not None else "")
# # # # # # # # # # # # #                 self.gender_entry.pack(pady=5)
# # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Contact:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #                 self.contact_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # #                 self.contact_entry.insert(0, patient[4] if patient[4] is not None else "")
# # # # # # # # # # # # #                 self.contact_entry.pack(pady=5)
# # # # # # # # # # # # #                 ctk.CTkLabel(self.frame, text="Medical History:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #                 self.history_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))
# # # # # # # # # # # # #                 self.history_entry.insert("1.0", "N/A" if patient[5] is None else patient[5])
# # # # # # # # # # # # #                 self.history_entry.pack(pady=5)
# # # # # # # # # # # # #                 break

# # # # # # # # # # # # #     def save_changes(self):
# # # # # # # # # # # # #         name = self.name_entry.get()
# # # # # # # # # # # # #         age = self.age_entry.get()
# # # # # # # # # # # # #         gender = self.gender_entry.get()
# # # # # # # # # # # # #         contact = self.contact_entry.get()
# # # # # # # # # # # # #         medical_history = self.history_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # # #         if not name:
# # # # # # # # # # # # #             messagebox.showerror("Error", "Name is required")
# # # # # # # # # # # # #             return
# # # # # # # # # # # # #         try:
# # # # # # # # # # # # #             age = int(age) if age else None
# # # # # # # # # # # # #         except ValueError:
# # # # # # # # # # # # #             messagebox.showerror("Error", "Invalid age")
# # # # # # # # # # # # #             return
# # # # # # # # # # # # #         if self.app.db.update_patient(self.patient_id, name, age, gender, contact, medical_history):
# # # # # # # # # # # # #             messagebox.showinfo("Success", "Patient updated successfully")
# # # # # # # # # # # # #             self.app.show_view_patients()

# # # # # # # # # # # # # # Add Prescription Screen Class
# # # # # # # # # # # # # class AddPrescriptionScreen:
# # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Add Prescription", font=("Roboto", 20, "bold"), text_color="#2B2D42").pack(pady=20)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Patient ID:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #         self.patient_id_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))
# # # # # # # # # # # # #         self.patient_id_entry.pack(pady=5)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Diagnosis:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #         self.diagnosis_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))
# # # # # # # # # # # # #         self.diagnosis_entry.pack(pady=5)
# # # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Medicines:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # # #         self.medicines_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))
# # # # # # # # # # # # #         self.medicines_entry.pack(pady=5)
# # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Save Prescription", fg_color="#2ECC71", hover_color="#27AE60", font=("Roboto", 14, "bold"), command=self.save_prescription).pack(pady=10)
# # # # # # # # # # # # #         ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", font=("Roboto", 14, "bold"), command=self.app.show_dashboard).pack(pady=10)

# # # # # # # # # # # # #     def save_prescription(self):
# # # # # # # # # # # # #         patient_id = self.patient_id_entry.get()
# # # # # # # # # # # # #         diagnosis = self.diagnosis_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # # #         medicines = self.medicines_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # # #         if not patient_id or not diagnosis or not medicines:
# # # # # # # # # # # # #             messagebox.showerror("Error", "All fields are required")
# # # # # # # # # # # # #             return
# # # # # # # # # # # # #         try:
# # # # # # # # # # # # #             patient_id = int(patient_id)
# # # # # # # # # # # # #         except ValueError:
# # # # # # # # # # # # #             messagebox.showerror("Error", "Invalid Patient ID")
# # # # # # # # # # # # #             return
# # # # # # # # # # # # #         if self.app.db.add_prescription(patient_id, self.app.current_doctor, diagnosis, medicines):
# # # # # # # # # # # # #             messagebox.showinfo("Success", "Prescription added successfully")
# # # # # # # # # # # # #             self.app.show_dashboard()

# # # # # # # # # # # # # # View Patients Screen Class
# # # # # # # # # # # # # class ViewPatientsScreen:
# # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
        
# # # # # # # # # # # # #         # Title
# # # # # # # # # # # # #         self.title_label = ctk.CTkLabel(self.frame, text="Patient List", font=("Roboto", 20, "bold"), text_color="#2B2D42")
# # # # # # # # # # # # #         self.title_label.grid(row=0, column=0, pady=(0, 20), sticky="w")
        
# # # # # # # # # # # # #         # Search Bar
# # # # # # # # # # # # #         self.search_entry = ctk.CTkEntry(self.frame, width=200, font=("Roboto", 14), placeholder_text="Search by Name")
# # # # # # # # # # # # #         self.search_entry.grid(row=1, column=0, pady=(0, 10), sticky="w")
# # # # # # # # # # # # #         self.search_entry.bind("<KeyRelease>", self.search_patients)
        
# # # # # # # # # # # # #         # Treeview
# # # # # # # # # # # # #         self.tree = ttk.Treeview(self.frame, columns=("ID", "Name", "Age", "Gender", "Contact", "Actions"), show="headings")
# # # # # # # # # # # # #         self.tree.heading("ID", text="ID")
# # # # # # # # # # # # #         self.tree.heading("Name", text="Name")
# # # # # # # # # # # # #         self.tree.heading("Age", text="Age")
# # # # # # # # # # # # #         self.tree.heading("Gender", text="Gender")
# # # # # # # # # # # # #         self.tree.heading("Contact", text="Contact")
# # # # # # # # # # # # #         self.tree.heading("Actions", text="Actions")
# # # # # # # # # # # # #         self.tree.column("ID", width=50)
# # # # # # # # # # # # #         self.tree.column("Name", width=150)
# # # # # # # # # # # # #         self.tree.column("Age", width=80)
# # # # # # # # # # # # #         self.tree.column("Gender", width=80)
# # # # # # # # # # # # #         self.tree.column("Contact", width=120)
# # # # # # # # # # # # #         self.tree.column("Actions", width=150)
# # # # # # # # # # # # #         self.tree.grid(row=2, column=0, pady=(0, 10), sticky="nsew")
        
# # # # # # # # # # # # #         # Configure grid weights
# # # # # # # # # # # # #         self.frame.grid_rowconfigure(2, weight=1)  # Allow Treeview to expand
# # # # # # # # # # # # #         self.frame.grid_rowconfigure(3, weight=0)  # Fixed row for buttons
# # # # # # # # # # # # #         self.frame.grid_columnconfigure(0, weight=1)
        
# # # # # # # # # # # # #         # Load data
# # # # # # # # # # # # #         self.load_patients()
        
# # # # # # # # # # # # #         # Back Button
# # # # # # # # # # # # #         self.back_button = ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # #                                        font=("Roboto", 14, "bold"), command=self.app.show_dashboard)
# # # # # # # # # # # # #         self.back_button.grid(row=3, column=0, pady=10, sticky="e")

# # # # # # # # # # # # #     def search_patients(self, event):
# # # # # # # # # # # # #         search_query = self.search_entry.get().lower()
# # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # #         patients = self.app.db.get_patients()
# # # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # # #             if search_query in str(patient[1]).lower():
# # # # # # # # # # # # #                 item = self.tree.insert("", "end", values=patient + ("",))  # Empty Actions column initially
# # # # # # # # # # # # #                 update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9", 
# # # # # # # # # # # # #                                          font=("Roboto", 10), command=lambda x=item: self.update_patient(x))
# # # # # # # # # # # # #                 delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # #                                          font=("Roboto", 10), command=lambda x=item: self.delete_patient(x))
# # # # # # # # # # # # #                 # Place buttons in a frame to avoid overlap
# # # # # # # # # # # # #                 action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # # #                 update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # #                 delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # #                 self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # # #     def load_patients(self):
# # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # #         patients = self.app.db.get_patients()
# # # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # # #             item = self.tree.insert("", "end", values=patient + ("",))  # Empty Actions column initially
# # # # # # # # # # # # #             update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9", 
# # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.update_patient(x))
# # # # # # # # # # # # #             delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.delete_patient(x))
# # # # # # # # # # # # #             # Place buttons in a frame to avoid overlap
# # # # # # # # # # # # #             action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # # #             update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # #             delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # #             self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # # #     def update_patient(self, item_id):
# # # # # # # # # # # # #         patient_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # # #         self.app.show_edit_patient(patient_id)

# # # # # # # # # # # # #     def delete_patient(self, item_id):
# # # # # # # # # # # # #         patient_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # # #         if messagebox.askyesno("Confirm", "Are you sure you want to delete this patient?"):
# # # # # # # # # # # # #             if self.app.db.delete_patient(patient_id):
# # # # # # # # # # # # #                 messagebox.showinfo("Success", "Patient deleted successfully")
# # # # # # # # # # # # #                 self.load_patients()

# # # # # # # # # # # # # # View Prescriptions Screen Class
# # # # # # # # # # # # # class ViewPrescriptionsScreen:
# # # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # # #         self.app = app
# # # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")
# # # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)
        
# # # # # # # # # # # # #         # Title
# # # # # # # # # # # # #         self.title_label = ctk.CTkLabel(self.frame, text="Prescription List", font=("Roboto", 20, "bold"), text_color="#2B2D42")
# # # # # # # # # # # # #         self.title_label.grid(row=0, column=0, pady=(0, 20), sticky="w")
        
# # # # # # # # # # # # #         # Search Bar
# # # # # # # # # # # # #         self.search_entry = ctk.CTkEntry(self.frame, width=200, font=("Roboto", 14), placeholder_text="Search by Patient Name")
# # # # # # # # # # # # #         self.search_entry.grid(row=1, column=0, pady=(0, 10), sticky="w")
# # # # # # # # # # # # #         self.search_entry.bind("<KeyRelease>", self.search_prescriptions)
        
# # # # # # # # # # # # #         # Treeview
# # # # # # # # # # # # #         self.tree = ttk.Treeview(self.frame, columns=("ID", "Date", "Patient", "Diagnosis", "Medicines", "Status", "Actions"), show="headings")
# # # # # # # # # # # # #         self.tree.heading("ID", text="ID")
# # # # # # # # # # # # #         self.tree.heading("Date", text="Date")
# # # # # # # # # # # # #         self.tree.heading("Patient", text="Patient Name")
# # # # # # # # # # # # #         self.tree.heading("Diagnosis", text="Diagnosis")
# # # # # # # # # # # # #         self.tree.heading("Medicines", text="Medicines")
# # # # # # # # # # # # #         self.tree.heading("Status", text="Status")
# # # # # # # # # # # # #         self.tree.heading("Actions", text="Actions")
# # # # # # # # # # # # #         self.tree.column("ID", width=50)
# # # # # # # # # # # # #         self.tree.column("Date", width=100)
# # # # # # # # # # # # #         self.tree.column("Patient", width=150)
# # # # # # # # # # # # #         self.tree.column("Diagnosis", width=200)
# # # # # # # # # # # # #         self.tree.column("Medicines", width=200)
# # # # # # # # # # # # #         self.tree.column("Status", width=100)
# # # # # # # # # # # # #         self.tree.column("Actions", width=150)
# # # # # # # # # # # # #         self.tree.grid(row=2, column=0, pady=(0, 10), sticky="nsew")
        
# # # # # # # # # # # # #         # Configure grid weights
# # # # # # # # # # # # #         self.frame.grid_rowconfigure(2, weight=1)  # Allow Treeview to expand
# # # # # # # # # # # # #         self.frame.grid_rowconfigure(3, weight=0)  # Fixed row for buttons
# # # # # # # # # # # # #         self.frame.grid_columnconfigure(0, weight=1)
        
# # # # # # # # # # # # #         # Load data
# # # # # # # # # # # # #         self.load_prescriptions()
        
# # # # # # # # # # # # #         # Back Button
# # # # # # # # # # # # #         self.back_button = ctk.CTkButton(self.frame, text="Back", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # #                                        font=("Roboto", 14, "bold"), command=self.app.show_dashboard)
# # # # # # # # # # # # #         self.back_button.grid(row=3, column=0, pady=10, sticky="e")

# # # # # # # # # # # # #     def search_prescriptions(self, event):
# # # # # # # # # # # # #         search_query = self.search_entry.get().lower()
# # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # #         prescriptions = self.app.db.get_prescriptions()
# # # # # # # # # # # # #         for prescription in prescriptions:
# # # # # # # # # # # # #             if search_query in str(prescription[5]).lower():  # Search by Patient Name
# # # # # # # # # # # # #                 item = self.tree.insert("", "end", values=prescription + ("",))  # Empty Actions column initially
# # # # # # # # # # # # #                 update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9", 
# # # # # # # # # # # # #                                          font=("Roboto", 10), command=lambda x=item: self.update_prescription(x))
# # # # # # # # # # # # #                 delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # #                                          font=("Roboto", 10), command=lambda x=item: self.delete_prescription(x))
# # # # # # # # # # # # #                 # Place buttons in a frame to avoid overlap
# # # # # # # # # # # # #                 action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # # #                 update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # #                 delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # #                 self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # # #     def load_prescriptions(self):
# # # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # # #         prescriptions = self.app.db.get_prescriptions()
# # # # # # # # # # # # #         for prescription in prescriptions:
# # # # # # # # # # # # #             item = self.tree.insert("", "end", values=prescription + ("",))  # Empty Actions column initially
# # # # # # # # # # # # #             update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9", 
# # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.update_prescription(x))
# # # # # # # # # # # # #             delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B", 
# # # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.delete_prescription(x))
# # # # # # # # # # # # #             # Place buttons in a frame to avoid overlap
# # # # # # # # # # # # #             action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # # #             update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # #             delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # # #             self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # # #     def update_prescription(self, item_id):
# # # # # # # # # # # # #         prescription_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # # #         self.app.show_add_prescription()  # Reuse AddPrescriptionScreen for simplicity

# # # # # # # # # # # # #     def delete_prescription(self, item_id):
# # # # # # # # # # # # #         prescription_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # # #         if messagebox.askyesno("Confirm", "Are you sure you want to delete this prescription?"):
# # # # # # # # # # # # #             if self.app.db.delete_prescription(prescription_id):
# # # # # # # # # # # # #                 messagebox.showinfo("Success", "Prescription deleted successfully")
# # # # # # # # # # # # #                 self.load_prescriptions()

# # # # # # # # # # # # # if __name__ == "__main__":
# # # # # # # # # # # # #     root = ctk.CTk()
# # # # # # # # # # # # #     app = PrescriptionApp(root)
# # # # # # # # # # # # #     root.mainloop()

# # # # # # # # # # # # import customtkinter as ctk
# # # # # # # # # # # # from tkinter import messagebox, ttk
# # # # # # # # # # # # import pyodbc
# # # # # # # # # # # # from datetime import datetime

# # # # # # # # # # # # # Step 1: Database Handler Class
# # # # # # # # # # # # class DatabaseHandler:
# # # # # # # # # # # #     def __init__(self):
# # # # # # # # # # # #         self.conn_str = (
# # # # # # # # # # # #             "DRIVER={ODBC Driver 17 for SQL Server};"
# # # # # # # # # # # #             "SERVER=localhost;"  # Replace with your server name
# # # # # # # # # # # #             "DATABASE=MedicalPrescriptionDB;"
# # # # # # # # # # # #             "Trusted_Connection=yes;"  # Windows Authentication
# # # # # # # # # # # #             # For SQL Authentication: "UID=sa;PWD=your_password;"
# # # # # # # # # # # #         )

# # # # # # # # # # # #     def connect(self):
# # # # # # # # # # # #         """Connect to SQL Server and return connection and cursor."""
# # # # # # # # # # # #         try:
# # # # # # # # # # # #             conn = pyodbc.connect(self.conn_str)
# # # # # # # # # # # #             return conn, conn.cursor()
# # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # #             messagebox.showerror("Database Error", f"Connection failed: {e}")
# # # # # # # # # # # #             return None, None

# # # # # # # # # # # #     def authenticate_doctor(self, username, password):
# # # # # # # # # # # #         """Check if doctor credentials are valid. Return DoctorID if valid."""
# # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # #         if not conn:
# # # # # # # # # # # #             return None
# # # # # # # # # # # #         try:
# # # # # # # # # # # #             query = "SELECT DoctorID FROM Doctors WHERE Username = ? AND Password = ?"
# # # # # # # # # # # #             print(f"Executing query: {query} with params: {username}, {password}")
# # # # # # # # # # # #             cursor.execute(query, (username, password))
# # # # # # # # # # # #             result = cursor.fetchone()
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return result[0] if result else None
# # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # #             messagebox.showerror("Database Error", f"Login error: {e}")
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return None

# # # # # # # # # # # #     def add_patient(self, name, age, gender, contact, medical_history):
# # # # # # # # # # # #         """Insert a new patient into the Patients table."""
# # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # #         if not conn:
# # # # # # # # # # # #             return False
# # # # # # # # # # # #         try:
# # # # # # # # # # # #             cursor.execute(
# # # # # # # # # # # #                 """
# # # # # # # # # # # #                 INSERT INTO Patients (Name, Age, Gender, Contact, MedicalHistory)
# # # # # # # # # # # #                 VALUES (?, ?, ?, ?, ?)
# # # # # # # # # # # #                 """,
# # # # # # # # # # # #                 (name, age, gender, contact, medical_history)
# # # # # # # # # # # #             )
# # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return True
# # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error adding patient: {e}")
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return False

# # # # # # # # # # # #     def add_prescription(self, patient_id, doctor_id, medicines, instructions):
# # # # # # # # # # # #         """Insert a new prescription into the Prescriptions table."""
# # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # #         if not conn:
# # # # # # # # # # # #             return False
# # # # # # # # # # # #         try:
# # # # # # # # # # # #             cursor.execute("SELECT PatientID FROM Patients WHERE PatientID = ?", (patient_id,))
# # # # # # # # # # # #             if not cursor.fetchone():
# # # # # # # # # # # #                 messagebox.showerror("Error", "Patient not found")
# # # # # # # # # # # #                 conn.close()
# # # # # # # # # # # #                 return False
# # # # # # # # # # # #             date = datetime.now().strftime("%Y-%m-%d")
# # # # # # # # # # # #             cursor.execute(
# # # # # # # # # # # #                 """
# # # # # # # # # # # #                 INSERT INTO Prescriptions (PatientID, DoctorID, PrescriptionDate, Medicines, Instructions)
# # # # # # # # # # # #                 VALUES (?, ?, ?, ?, ?)
# # # # # # # # # # # #                 """,
# # # # # # # # # # # #                 (patient_id, doctor_id, date, medicines, instructions)
# # # # # # # # # # # #             )
# # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return True
# # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error adding prescription: {e}")
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return False

# # # # # # # # # # # #     def delete_patient(self, patient_id):
# # # # # # # # # # # #         """Delete a patient from the Patients table."""
# # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # #         if not conn:
# # # # # # # # # # # #             return False
# # # # # # # # # # # #         try:
# # # # # # # # # # # #             cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
# # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return True
# # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error deleting patient: {e}")
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return False

# # # # # # # # # # # #     def delete_prescription(self, prescription_id):
# # # # # # # # # # # #         """Delete a prescription from the Prescriptions table."""
# # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # #         if not conn:
# # # # # # # # # # # #             return False
# # # # # # # # # # # #         try:
# # # # # # # # # # # #             cursor.execute("DELETE FROM Prescriptions WHERE PrescriptionID = ?", (prescription_id,))
# # # # # # # # # # # #             conn.commit()
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return True
# # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error deleting prescription: {e}")
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return False

# # # # # # # # # # # #     def get_patients(self):
# # # # # # # # # # # #         """Retrieve all patients for display."""
# # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # #         if not conn:
# # # # # # # # # # # #             return []
# # # # # # # # # # # #         try:
# # # # # # # # # # # #             cursor.execute("SELECT PatientID, Name, Age, Gender, Contact FROM Patients")
# # # # # # # # # # # #             patients = cursor.fetchall()
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return patients
# # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error fetching patients: {e}")
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return []

# # # # # # # # # # # #     def get_prescriptions(self):
# # # # # # # # # # # #         """Retrieve all prescriptions with patient names for display."""
# # # # # # # # # # # #         conn, cursor = self.connect()
# # # # # # # # # # # #         if not conn:
# # # # # # # # # # # #             return []
# # # # # # # # # # # #         try:
# # # # # # # # # # # #             cursor.execute("""
# # # # # # # # # # # #                 SELECT p.PrescriptionID, p.PrescriptionDate, p.Medicines, p.Instructions, pt.Name
# # # # # # # # # # # #                 FROM Prescriptions p
# # # # # # # # # # # #                 JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # # # # #             """)
# # # # # # # # # # # #             prescriptions = cursor.fetchall()
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return prescriptions
# # # # # # # # # # # #         except pyodbc.Error as e:
# # # # # # # # # # # #             messagebox.showerror("Database Error", f"Error fetching prescriptions: {e}")
# # # # # # # # # # # #             conn.close()
# # # # # # # # # # # #             return []

# # # # # # # # # # # # # Step 2: Main Application Class
# # # # # # # # # # # # class PrescriptionApp:
# # # # # # # # # # # #     def __init__(self, root):
# # # # # # # # # # # #         self.root = root
# # # # # # # # # # # #         self.root.title("Digital Prescription System")
# # # # # # # # # # # #         self.root.geometry("800x600")
# # # # # # # # # # # #         ctk.set_appearance_mode("light")
# # # # # # # # # # # #         ctk.set_default_color_theme("pink")

# # # # # # # # # # # #         self.db = DatabaseHandler()
# # # # # # # # # # # #         self.current_doctor = None

# # # # # # # # # # # #         self.show_login_screen()

# # # # # # # # # # # #     def clear_screen(self):
# # # # # # # # # # # #         for widget in self.root.winfo_children():
# # # # # # # # # # # #             widget.destroy()

# # # # # # # # # # # #     def show_login_screen(self):
# # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # #         LoginScreen(self)

# # # # # # # # # # # #     def show_dashboard(self):
# # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # #         DashboardScreen(self)

# # # # # # # # # # # #     def show_add_patient(self):
# # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # #         AddPatientScreen(self)

# # # # # # # # # # # #     def show_add_prescription(self):
# # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # #         AddPrescriptionScreen(self)

# # # # # # # # # # # #     def show_view_patients(self):
# # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # #         ViewPatientsScreen(self)

# # # # # # # # # # # #     def show_view_prescriptions(self):
# # # # # # # # # # # #         self.clear_screen()
# # # # # # # # # # # #         ViewPrescriptionsScreen(self)

# # # # # # # # # # # # # Step 3: Login Screen Class
# # # # # # # # # # # # class LoginScreen:
# # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # #         self.app = app
# # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")  # Changed to aqua background
# # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

# # # # # # # # # # # #         ctk.CTkLabel(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Digital Prescription System",
# # # # # # # # # # # #             font=("jokerman", 40, "bold"),
# # # # # # # # # # # #             text_color="#2B2D42"
# # # # # # # # # # # #         ).pack(pady=30)

# # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Username:", font=("Roboto", 14)).pack(pady=8)
# # # # # # # # # # # #         self.username_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
# # # # # # # # # # # #         self.username_entry.pack(pady=5)

# # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Password:", font=("Roboto", 14)).pack(pady=8)
# # # # # # # # # # # #         self.password_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14), show="*")  # Increased width
# # # # # # # # # # # #         self.password_entry.pack(pady=5)

# # # # # # # # # # # #         ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Login",
# # # # # # # # # # # #             fg_color="#3498DB",
# # # # # # # # # # # #             hover_color="#2980B9",
# # # # # # # # # # # #             font=("Roboto", 14, "bold"),
# # # # # # # # # # # #             command=self.login
# # # # # # # # # # # #         ).pack(pady=20)

# # # # # # # # # # # #         # Back Button (right-aligned)
# # # # # # # # # # # #         self.back_button = ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Back",
# # # # # # # # # # # #             fg_color="#E74C3C",
# # # # # # # # # # # #             hover_color="#C0392B",
# # # # # # # # # # # #             font=("Roboto", 14, "bold"),
# # # # # # # # # # # #             command=self.app.root.quit  # Exit application
# # # # # # # # # # # #         )
# # # # # # # # # # # #         self.back_button.pack(pady=10, side="right")

# # # # # # # # # # # #     def login(self):
# # # # # # # # # # # #         username = self.username_entry.get()
# # # # # # # # # # # #         password = self.password_entry.get()
# # # # # # # # # # # #         if not username or not password:
# # # # # # # # # # # #             messagebox.showerror("Error", "Please enter username and password")
# # # # # # # # # # # #             return
# # # # # # # # # # # #         print(f"Attempting login with username: {username}, password: {password}")
# # # # # # # # # # # #         doctor_id = self.app.db.authenticate_doctor(username, password)
# # # # # # # # # # # #         print(f"Doctor ID returned: {doctor_id}")
# # # # # # # # # # # #         if doctor_id:
# # # # # # # # # # # #             self.app.current_doctor = doctor_id
# # # # # # # # # # # #             self.app.show_dashboard()
# # # # # # # # # # # #         else:
# # # # # # # # # # # #             messagebox.showerror("Error", "Invalid username or password")

# # # # # # # # # # # # # Step 4: Dashboard Screen Class
# # # # # # # # # # # # class DashboardScreen:
# # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # #         self.app = app
# # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")  # Changed to aqua background
# # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

# # # # # # # # # # # #         ctk.CTkLabel(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Welcome, Doctor!",
# # # # # # # # # # # #             font=("Roboto", 40, "bold"),
# # # # # # # # # # # #             text_color="#2B2D42"
# # # # # # # # # # # #         ).pack(pady=30)

# # # # # # # # # # # #         ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Add Patient",
# # # # # # # # # # # #             fg_color="#3498DB",
# # # # # # # # # # # #             hover_color="#2980B9",
# # # # # # # # # # # #             font=("Roboto", 40, "bold"),
# # # # # # # # # # # #             command=self.app.show_add_patient
# # # # # # # # # # # #         ).pack(pady=20)
# # # # # # # # # # # #         ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Add Prescription",
# # # # # # # # # # # #             fg_color="#3498DB",
# # # # # # # # # # # #             hover_color="#2980B9",
# # # # # # # # # # # #             font=("Roboto", 40, "bold"),
# # # # # # # # # # # #             command=self.app.show_add_prescription
# # # # # # # # # # # #         ).pack(pady=20)
# # # # # # # # # # # #         ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="View Patients",
# # # # # # # # # # # #             fg_color="#3498DB",
# # # # # # # # # # # #             hover_color="#2980B9",
# # # # # # # # # # # #             font=("Roboto", 40, "bold"),
# # # # # # # # # # # #             command=self.app.show_view_patients
# # # # # # # # # # # #         ).pack(pady=20)
# # # # # # # # # # # #         ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="View Prescriptions",
# # # # # # # # # # # #             fg_color="#3498DB",
# # # # # # # # # # # #             hover_color="#2980B9",
# # # # # # # # # # # #             font=("Roboto", 40, "bold"),
# # # # # # # # # # # #             command=self.app.show_view_prescriptions
# # # # # # # # # # # #         ).pack(pady=20)
# # # # # # # # # # # #         ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Logout",
# # # # # # # # # # # #             fg_color="#E74C3C",
# # # # # # # # # # # #             hover_color="#C0392B",
# # # # # # # # # # # #             font=("Roboto", 40, "bold"),
# # # # # # # # # # # #             command=self.app.show_login_screen
# # # # # # # # # # # #         ).pack(pady=20)

# # # # # # # # # # # #         # Back Button (right-aligned)
# # # # # # # # # # # #         self.back_button = ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Back",
# # # # # # # # # # # #             fg_color="#E74C3C",
# # # # # # # # # # # #             hover_color="#C0392B",
# # # # # # # # # # # #             font=("Roboto", 14, "bold"),
# # # # # # # # # # # #             command=self.app.show_login_screen
# # # # # # # # # # # #         )
# # # # # # # # # # # #         self.back_button.pack(pady=10, side="right")

# # # # # # # # # # # # # Step 5: Add Patient Screen Class
# # # # # # # # # # # # class AddPatientScreen:
# # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # #         self.app = app
# # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")  # Changed to aqua background
# # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

# # # # # # # # # # # #         ctk.CTkLabel(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Add New Patient",
# # # # # # # # # # # #             font=("Roboto", 40, "bold"),
# # # # # # # # # # # #             text_color="#2B2D42"
# # # # # # # # # # # #         ).pack(pady=20)

# # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Name:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # #         self.name_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
# # # # # # # # # # # #         self.name_entry.pack(pady=5)

# # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Age:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # #         self.age_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
# # # # # # # # # # # #         self.age_entry.pack(pady=5)

# # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Gender:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # #         self.gender_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
# # # # # # # # # # # #         self.gender_entry.pack(pady=5)

# # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Contact:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # #         self.contact_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
# # # # # # # # # # # #         self.contact_entry.pack(pady=5)

# # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Medical History:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # #         self.history_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))  # Increased size
# # # # # # # # # # # #         self.history_entry.pack(pady=5)

# # # # # # # # # # # #         ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Save Patient",
# # # # # # # # # # # #             fg_color="#2ECC71",
# # # # # # # # # # # #             hover_color="#27AE60",
# # # # # # # # # # # #             font=("Roboto", 14, "bold"),
# # # # # # # # # # # #             command=self.save_patient
# # # # # # # # # # # #         ).pack(pady=10)
# # # # # # # # # # # #         ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Back",
# # # # # # # # # # # #             fg_color="#E74C3C",
# # # # # # # # # # # #             hover_color="#C0392B",
# # # # # # # # # # # #             font=("Roboto", 14, "bold"),
# # # # # # # # # # # #             command=self.app.show_dashboard
# # # # # # # # # # # #         ).pack(pady=10)

# # # # # # # # # # # #     def save_patient(self):
# # # # # # # # # # # #         name = self.name_entry.get()
# # # # # # # # # # # #         age = self.age_entry.get()
# # # # # # # # # # # #         gender = self.gender_entry.get()
# # # # # # # # # # # #         contact = self.contact_entry.get()
# # # # # # # # # # # #         medical_history = self.history_entry.get("1.0", "end-1c").strip()

# # # # # # # # # # # #         if not name:
# # # # # # # # # # # #             messagebox.showerror("Error", "Name is required")
# # # # # # # # # # # #             return
# # # # # # # # # # # #         try:
# # # # # # # # # # # #             age = int(age) if age else None
# # # # # # # # # # # #         except ValueError:
# # # # # # # # # # # #             messagebox.showerror("Error", "Invalid age")
# # # # # # # # # # # #             return

# # # # # # # # # # # #         if self.app.db.add_patient(name, age, gender, contact, medical_history):
# # # # # # # # # # # #             messagebox.showinfo("Success", "Patient added successfully")
# # # # # # # # # # # #             self.app.show_dashboard()

# # # # # # # # # # # # # Step 6: Add Prescription Screen Class
# # # # # # # # # # # # class AddPrescriptionScreen:
# # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # #         self.app = app
# # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")  # Changed to aqua background
# # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

# # # # # # # # # # # #         ctk.CTkLabel(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Add Prescription",
# # # # # # # # # # # #             font=("Roboto", 20, "bold"),
# # # # # # # # # # # #             text_color="#2B2D42"
# # # # # # # # # # # #         ).pack(pady=20)

# # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Patient ID:", font=("book antique", 14)).pack(pady=5)
# # # # # # # # # # # #         self.patient_id_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
# # # # # # # # # # # #         self.patient_id_entry.pack(pady=5)

# # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Medicines (e.g., Paracetamol, 500mg, 2x daily, 5 days):", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # #         self.medicines_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))  # Increased size
# # # # # # # # # # # #         self.medicines_entry.pack(pady=5)

# # # # # # # # # # # #         ctk.CTkLabel(self.frame, text="Instructions:", font=("Roboto", 14)).pack(pady=5)
# # # # # # # # # # # #         self.instructions_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))  # Increased size
# # # # # # # # # # # #         self.instructions_entry.pack(pady=5)

# # # # # # # # # # # #         ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Save Prescription",
# # # # # # # # # # # #             fg_color="#2ECC71",
# # # # # # # # # # # #             hover_color="#27AE60",
# # # # # # # # # # # #             font=("Roboto", 14, "bold"),
# # # # # # # # # # # #             command=self.save_prescription
# # # # # # # # # # # #         ).pack(pady=10)
# # # # # # # # # # # #         ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Back",
# # # # # # # # # # # #             fg_color="#E74C3C",
# # # # # # # # # # # #             hover_color="#C0392B",
# # # # # # # # # # # #             font=("Roboto", 14, "bold"),
# # # # # # # # # # # #             command=self.app.show_dashboard
# # # # # # # # # # # #         ).pack(pady=10)

# # # # # # # # # # # #     def save_prescription(self):
# # # # # # # # # # # #         patient_id = self.patient_id_entry.get()
# # # # # # # # # # # #         medicines = self.medicines_entry.get("1.0", "end-1c").strip()
# # # # # # # # # # # #         instructions = self.instructions_entry.get("1.0", "end-1c").strip()

# # # # # # # # # # # #         if not patient_id or not medicines:
# # # # # # # # # # # #             messagebox.showerror("Error", "Patient ID and medicines are required")
# # # # # # # # # # # #             return
# # # # # # # # # # # #         try:
# # # # # # # # # # # #             patient_id = int(patient_id)
# # # # # # # # # # # #         except ValueError:
# # # # # # # # # # # #             messagebox.showerror("Error", "Invalid Patient ID")
# # # # # # # # # # # #             return

# # # # # # # # # # # #         if self.app.db.add_prescription(patient_id, self.app.current_doctor, medicines, instructions):
# # # # # # # # # # # #             messagebox.showinfo("Success", "Prescription added successfully")
# # # # # # # # # # # #             self.app.show_dashboard()

# # # # # # # # # # # # # Step 7: View Patients Screen Class
# # # # # # # # # # # # class ViewPatientsScreen:
# # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # #         self.app = app
# # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")  # Changed to aqua background
# # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

# # # # # # # # # # # #         ctk.CTkLabel(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Patient List",
# # # # # # # # # # # #             font=("Roboto", 20, "bold"),
# # # # # # # # # # # #             text_color="#2B2D42"
# # # # # # # # # # # #         ).pack(pady=20)

# # # # # # # # # # # #         # Search Bar
# # # # # # # # # # # #         self.search_entry = ctk.CTkEntry(self.frame, width=200, font=("Roboto", 14), placeholder_text="Search by Name")
# # # # # # # # # # # #         self.search_entry.pack(pady=10)
# # # # # # # # # # # #         self.search_entry.bind("<KeyRelease>", self.search_patients)

# # # # # # # # # # # #         # Treeview
# # # # # # # # # # # #         self.tree = ttk.Treeview(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             columns=("ID", "Name", "Age", "Gender", "Contact", "Actions"),
# # # # # # # # # # # #             show="headings",
# # # # # # # # # # # #             style="Treeview"
# # # # # # # # # # # #         )
# # # # # # # # # # # #         self.tree.heading("ID", text="ID")
# # # # # # # # # # # #         self.tree.heading("Name", text="Name")
# # # # # # # # # # # #         self.tree.heading("Age", text="Age")
# # # # # # # # # # # #         self.tree.heading("Gender", text="Gender")
# # # # # # # # # # # #         self.tree.heading("Contact", text="Contact")
# # # # # # # # # # # #         self.tree.heading("Actions", text="Actions")
# # # # # # # # # # # #         self.tree.column("ID", width=50)
# # # # # # # # # # # #         self.tree.column("Name", width=100)
# # # # # # # # # # # #         self.tree.column("Age", width=50)
# # # # # # # # # # # #         self.tree.column("Gender", width=80)
# # # # # # # # # # # #         self.tree.column("Contact", width=100)
# # # # # # # # # # # #         self.tree.column("Actions", width=150)
# # # # # # # # # # # #         self.tree.pack(pady=10, fill="both", expand=True)

# # # # # # # # # # # #         # Load data
# # # # # # # # # # # #         self.load_patients()

# # # # # # # # # # # #         # Back Button (right-aligned)
# # # # # # # # # # # #         self.back_button = ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Back",
# # # # # # # # # # # #             fg_color="#E74C3C",
# # # # # # # # # # # #             hover_color="#C0392B",
# # # # # # # # # # # #             font=("Roboto", 14, "bold"),
# # # # # # # # # # # #             command=self.app.show_dashboard
# # # # # # # # # # # #         )
# # # # # # # # # # # #         self.back_button.pack(pady=10, side="right")

# # # # # # # # # # # #     def search_patients(self, event):
# # # # # # # # # # # #         search_query = self.search_entry.get().lower()
# # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # #         patients = self.app.db.get_patients()
# # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # #             if search_query in str(patient[1]).lower():  # Search by Name
# # # # # # # # # # # #                 item = self.tree.insert("", "end", values=patient + ("",))  # Empty Actions column initially
# # # # # # # # # # # #                 update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9",
# # # # # # # # # # # #                                          font=("Roboto", 10), command=lambda x=item: self.update_patient(x))
# # # # # # # # # # # #                 delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B",
# # # # # # # # # # # #                                          font=("Roboto", 10), command=lambda x=item: self.delete_patient(x))
# # # # # # # # # # # #                 # Place buttons in a frame to avoid overlap
# # # # # # # # # # # #                 action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # #                 update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # #                 delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # #                 self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # #     def load_patients(self):
# # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # #         patients = self.app.db.get_patients()
# # # # # # # # # # # #         for patient in patients:
# # # # # # # # # # # #             item = self.tree.insert("", "end", values=patient + ("",))  # Empty Actions column initially
# # # # # # # # # # # #             update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9",
# # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.update_patient(x))
# # # # # # # # # # # #             delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B",
# # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.delete_patient(x))
# # # # # # # # # # # #             # Place buttons in a frame to avoid overlap
# # # # # # # # # # # #             action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # #             update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # #             delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # #             self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # #     def update_patient(self, item_id):
# # # # # # # # # # # #         patient_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # #         self.app.show_add_patient()  # Placeholder; ideally use an EditPatientScreen

# # # # # # # # # # # #     def delete_patient(self, item_id):
# # # # # # # # # # # #         patient_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # #         if messagebox.askyesno("Confirm", "Are you sure you want to delete this patient?"):
# # # # # # # # # # # #             if self.app.db.delete_patient(patient_id):
# # # # # # # # # # # #                 messagebox.showinfo("Success", "Patient deleted successfully")
# # # # # # # # # # # #                 self.load_patients()

# # # # # # # # # # # # # Step 8: View Prescriptions Screen Class
# # # # # # # # # # # # class ViewPrescriptionsScreen:
# # # # # # # # # # # #     def __init__(self, app):
# # # # # # # # # # # #         self.app = app
# # # # # # # # # # # #         self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")  # Changed to aqua background
# # # # # # # # # # # #         self.frame.pack(expand=True, fill="both", padx=20, pady=20)

# # # # # # # # # # # #         ctk.CTkLabel(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Prescription List",
# # # # # # # # # # # #             font=("Roboto", 20, "bold"),
# # # # # # # # # # # #             text_color="#2B2D42"
# # # # # # # # # # # #         ).pack(pady=20)

# # # # # # # # # # # #         # Search Bar
# # # # # # # # # # # #         self.search_entry = ctk.CTkEntry(self.frame, width=200, font=("Roboto", 14), placeholder_text="Search by Patient Name")
# # # # # # # # # # # #         self.search_entry.pack(pady=10)
# # # # # # # # # # # #         self.search_entry.bind("<KeyRelease>", self.search_prescriptions)

# # # # # # # # # # # #         # Treeview
# # # # # # # # # # # #         self.tree = ttk.Treeview(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             columns=("ID", "Date", "Patient", "Medicines", "Instructions", "Actions"),
# # # # # # # # # # # #             show="headings",
# # # # # # # # # # # #             style="Treeview"
# # # # # # # # # # # #         )
# # # # # # # # # # # #         self.tree.heading("ID", text="ID")
# # # # # # # # # # # #         self.tree.heading("Date", text="Date")
# # # # # # # # # # # #         self.tree.heading("Patient", text="Patient Name")
# # # # # # # # # # # #         self.tree.heading("Medicines", text="Medicines")
# # # # # # # # # # # #         self.tree.heading("Instructions", text="Instructions")
# # # # # # # # # # # #         self.tree.heading("Actions", text="Actions")
# # # # # # # # # # # #         self.tree.column("ID", width=40)
# # # # # # # # # # # #         self.tree.column("Date", width=80)
# # # # # # # # # # # #         self.tree.column("Patient", width=100)
# # # # # # # # # # # #         self.tree.column("Medicines", width=100)
# # # # # # # # # # # #         self.tree.column("Instructions", width=150)
# # # # # # # # # # # #         self.tree.column("Actions", width=150)
# # # # # # # # # # # #         self.tree.pack(pady=10, fill="both", expand=True)

# # # # # # # # # # # #         # Load data
# # # # # # # # # # # #         self.load_prescriptions()

# # # # # # # # # # # #         # Back Button (right-aligned)
# # # # # # # # # # # #         self.back_button = ctk.CTkButton(
# # # # # # # # # # # #             self.frame,
# # # # # # # # # # # #             text="Back",
# # # # # # # # # # # #             fg_color="#E74C3C",
# # # # # # # # # # # #             hover_color="#C0392B",
# # # # # # # # # # # #             font=("Roboto", 14, "bold"),
# # # # # # # # # # # #             command=self.app.show_dashboard
# # # # # # # # # # # #         )
# # # # # # # # # # # #         self.back_button.pack(pady=10, side="right")

# # # # # # # # # # # #     def search_prescriptions(self, event):
# # # # # # # # # # # #         search_query = self.search_entry.get().lower()
# # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # #         prescriptions = self.app.db.get_prescriptions()
# # # # # # # # # # # #         for prescription in prescriptions:
# # # # # # # # # # # #             if search_query in str(prescription[4]).lower():  # Search by Patient Name
# # # # # # # # # # # #                 item = self.tree.insert("", "end", values=prescription + ("",))  # Empty Actions column initially
# # # # # # # # # # # #                 update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9",
# # # # # # # # # # # #                                          font=("Roboto", 10), command=lambda x=item: self.update_prescription(x))
# # # # # # # # # # # #                 delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B",
# # # # # # # # # # # #                                          font=("Roboto", 10), command=lambda x=item: self.delete_prescription(x))
# # # # # # # # # # # #                 # Place buttons in a frame to avoid overlap
# # # # # # # # # # # #                 action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # #                 update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # #                 delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # #                 self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # #     def load_prescriptions(self):
# # # # # # # # # # # #         for item in self.tree.get_children():
# # # # # # # # # # # #             self.tree.delete(item)
# # # # # # # # # # # #         prescriptions = self.app.db.get_prescriptions()
# # # # # # # # # # # #         for prescription in prescriptions:
# # # # # # # # # # # #             item = self.tree.insert("", "end", values=prescription + ("",))  # Empty Actions column initially
# # # # # # # # # # # #             update_btn = ctk.CTkButton(self.frame, text="Update", fg_color="#3498DB", hover_color="#2980B9",
# # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.update_prescription(x))
# # # # # # # # # # # #             delete_btn = ctk.CTkButton(self.frame, text="Delete", fg_color="#E74C3C", hover_color="#C0392B",
# # # # # # # # # # # #                                      font=("Roboto", 10), command=lambda x=item: self.delete_prescription(x))
# # # # # # # # # # # #             # Place buttons in a frame to avoid overlap
# # # # # # # # # # # #             action_frame = ctk.CTkFrame(self.frame)
# # # # # # # # # # # #             update_btn.grid(row=0, column=0, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # #             delete_btn.grid(row=0, column=1, padx=2, pady=2, in_=action_frame)
# # # # # # # # # # # #             self.tree.set(item, "Actions", action_frame)

# # # # # # # # # # # #     def update_prescription(self, item_id):
# # # # # # # # # # # #         prescription_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # #         self.app.show_add_prescription()  # Placeholder; ideally use an EditPrescriptionScreen

# # # # # # # # # # # #     def delete_prescription(self, item_id):
# # # # # # # # # # # #         prescription_id = int(self.tree.item(item_id, "values")[0])
# # # # # # # # # # # #         if messagebox.askyesno("Confirm", "Are you sure you want to delete this prescription?"):
# # # # # # # # # # # #             if self.app.db.delete_prescription(prescription_id):
# # # # # # # # # # # #                 messagebox.showinfo("Success", "Prescription deleted successfully")
# # # # # # # # # # # #                 self.load_prescriptions()

# # # # # # # # # # # # # Step 9: Run the Application
# # # # # # # # # # # # if __name__ == "__main__":
# # # # # # # # # # # #     root = ctk.CTk()
# # # # # # # # # # # #     app = PrescriptionApp(root)
# # # # # # # # # # # #     root.mainloop()


# # # # # # # # # # import tkinter as tk
# # # # # # # # # # from tkinter import ttk, messagebox
# # # # # # # # # # import pyodbc
# # # # # # # # # # from PIL import Image, ImageTk
# # # # # # # # # # import datetime
# # # # # # # # # # import csv
# # # # # # # # # # import re

# # # # # # # # # # # Database connection
# # # # # # # # # # def connect_db():
# # # # # # # # # #     try:
# # # # # # # # # #         return pyodbc.connect(
# # # # # # # # # #             'DRIVER={ODBC Driver 17 for SQL Server};'
# # # # # # # # # #             'SERVER=localhost;'  # Replace with your SQL Server name
# # # # # # # # # #             'DATABASE=medicalPrescriptionDB;'
# # # # # # # # # #             'Trusted_Connection=yes;'
# # # # # # # # # #         )
# # # # # # # # # #     except Exception as e:
# # # # # # # # # #         messagebox.showerror("Error", f"Database connection failed: {str(e)}")
# # # # # # # # # #         return None

# # # # # # # # # # # Main Application
# # # # # # # # # # class PrescriptionSystem:
# # # # # # # # # #     def __init__(self, root):
# # # # # # # # # #         self.root = root
# # # # # # # # # #         self.root.title("Digital Prescription System")
# # # # # # # # # #         self.root.geometry("900x600")
# # # # # # # # # #         self.root.configure(bg="#E1F5FE")  # Light blue background

# # # # # # # # # #         # Welcome Page
# # # # # # # # # #         self.show_welcome()

# # # # # # # # # #     def show_welcome(self):
# # # # # # # # # #         self.frame = tk.Frame(self.root, bg="#E1F5FE")
# # # # # # # # # #         self.frame.pack(fill="both", expand=True)

# # # # # # # # # #         # Image
# # # # # # # # # #         try:
# # # # # # # # # #             img = Image.open("medical_logo.png")  # Replace with your image path
# # # # # # # # # #             img = img.resize((150, 150), Image.LANCZOS)
# # # # # # # # # #             self.photo = ImageTk.PhotoImage(img)
# # # # # # # # # #             tk.Label(self.frame, image=self.photo, bg="#E1F5FE").pack(pady=10)
# # # # # # # # # #         except:
# # # # # # # # # #             tk.Label(self.frame, text="[Image Not Found]", bg="#E1F5FE", fg="red").pack(pady=10)

# # # # # # # # # #         tk.Label(self.frame, text="Digital Prescription System", font=("Arial", 20, "bold"), bg="#E1F5FE", fg="#0277BD").pack(pady=10)
# # # # # # # # # #         tk.Button(self.frame, text="Start", font=("Arial", 12), bg="#0277BD", fg="white", command=self.show_main).pack(pady=10)

# # # # # # # # # #     def show_main(self):
# # # # # # # # # #         self.frame.destroy()

# # # # # # # # # #         # Main Frame
# # # # # # # # # #         self.frame = tk.Frame(self.root, bg="#E1F5FE")
# # # # # # # # # #         self.frame.pack(fill="both", expand=True)

# # # # # # # # # #         # Tabs for Patient and Prescription Management
# # # # # # # # # #         self.notebook = ttk.Notebook(self.frame)
# # # # # # # # # #         self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

# # # # # # # # # #         # Patient Tab
# # # # # # # # # #         self.patient_tab = tk.Frame(self.notebook, bg="#E1F5FE")
# # # # # # # # # #         self.notebook.add(self.patient_tab, text="Patient Management")
# # # # # # # # # #         self.setup_patient_tab()

# # # # # # # # # #         # Prescription Tab
# # # # # # # # # #         self.prescription_tab = tk.Frame(self.notebook, bg="#E1F5FE")
# # # # # # # # # #         self.notebook.add(self.prescription_tab, text="Prescription Management")
# # # # # # # # # #         self.setup_prescription_tab()

# # # # # # # # # #     def setup_patient_tab(self):
# # # # # # # # # #         # Form
# # # # # # # # # #         form = tk.Frame(self.patient_tab, bg="#E1F5FE")
# # # # # # # # # #         form.pack(pady=10)

# # # # # # # # # #         tk.Label(form, text="Patient Name:", bg="#E1F5FE", font=("Arial", 10)).grid(row=0, column=0, padx=5, pady=5)
# # # # # # # # # #         self.p_name = tk.Entry(form, font=("Arial", 10))
# # # # # # # # # #         self.p_name.grid(row=0, column=1, padx=5)

# # # # # # # # # #         tk.Label(form, text="Age:", bg="#E1F5FE", font=("Arial", 10)).grid(row=1, column=0, padx=5, pady=5)
# # # # # # # # # #         self.p_age = tk.Entry(form, font=("Arial", 10))
# # # # # # # # # #         self.p_age.grid(row=1, column=1, padx=5)

# # # # # # # # # #         tk.Label(form, text="Gender:", bg="#E1F5FE", font=("Arial", 10)).grid(row=2, column=0, padx=5, pady=5)
# # # # # # # # # #         self.p_gender = ttk.Combobox(form, values=["Male", "Female", "Other"], font=("Arial", 10))
# # # # # # # # # #         self.p_gender.grid(row=2, column=1, padx=5)

# # # # # # # # # #         tk.Label(form, text="Phone:", bg="#E1F5FE", font=("Arial", 10)).grid(row=3, column=0, padx=5, pady=5)
# # # # # # # # # #         self.p_phone = tk.Entry(form, font=("Arial", 10))
# # # # # # # # # #         self.p_phone.grid(row=3, column=1, padx=5)

# # # # # # # # # #         # Buttons
# # # # # # # # # #         btn_frame = tk.Frame(self.patient_tab, bg="#E1F5FE")
# # # # # # # # # #         btn_frame.pack(pady=5)
# # # # # # # # # #         tk.Button(btn_frame, text="Add Patient", bg="#4CAF50", fg="white", command=self.add_patient).pack(side="left", padx=5)
# # # # # # # # # #         tk.Button(btn_frame, text="Delete Patient", bg="#F44336", fg="white", command=self.delete_patient).pack(side="left", padx=5)
# # # # # # # # # #         tk.Button(btn_frame, text="Clear", bg="#757575", fg="white", command=self.clear_patient).pack(side="left", padx=5)

# # # # # # # # # #         # Patient Table
# # # # # # # # # #         self.patient_tree = ttk.Treeview(self.patient_tab, columns=("ID", "Name", "Age", "Gender", "Phone"), show="headings")
# # # # # # # # # #         self.patient_tree.heading("ID", text="ID")
# # # # # # # # # #         self.patient_tree.heading("Name", text="Name")
# # # # # # # # # #         self.patient_tree.heading("Age", text="Age")
# # # # # # # # # #         self.patient_tree.heading("Gender", text="Gender")
# # # # # # # # # #         self.patient_tree.heading("Phone", text="Phone")
# # # # # # # # # #         self.patient_tree.pack(fill="both", expand=True, padx=10, pady=10)
# # # # # # # # # #         self.patient_tree.bind("<<TreeviewSelect>>", self.select_patient)

# # # # # # # # # #         self.load_patients()

# # # # # # # # # #     def setup_prescription_tab(self):
# # # # # # # # # #         # Form
# # # # # # # # # #         form = tk.Frame(self.prescription_tab, bg="#E1F5FE")
# # # # # # # # # #         form.pack(pady=10)

# # # # # # # # # #         tk.Label(form, text="Patient:", bg="#E1F5FE", font=("Arial", 10)).grid(row=0, column=0, padx=5, pady=5)
# # # # # # # # # #         self.patient_combo = ttk.Combobox(form, font=("Arial", 10))
# # # # # # # # # #         self.patient_combo.grid(row=0, column=1, padx=5)
# # # # # # # # # #         self.load_patient_combo()

# # # # # # # # # #         tk.Label(form, text="Medication:", bg="#E1F5FE", font=("Arial", 10)).grid(row=1, column=0, padx=5, pady=5)
# # # # # # # # # #         self.medication = tk.Entry(form, font=("Arial", 10))
# # # # # # # # # #         self.medication.grid(row=1, column=1, padx=5)

# # # # # # # # # #         tk.Label(form, text="Dosage:", bg="#E1F5FE", font=("Arial", 10)).grid(row=2, column=0, padx=5, pady=5)
# # # # # # # # # #         self.dosage = tk.Entry(form, font=("Arial", 10))
# # # # # # # # # #         self.dosage.grid(row=2, column=1, padx=5)

# # # # # # # # # #         tk.Label(form, text="Doctor:", bg="#E1F5FE", font=("Arial", 10)).grid(row=3, column=0, padx=5, pady=5)
# # # # # # # # # #         self.doctor = tk.Entry(form, font=("Arial", 10))
# # # # # # # # # #         self.doctor.grid(row=3, column=1, padx=5)

# # # # # # # # # #         # Buttons
# # # # # # # # # #         btn_frame = tk.Frame(self.prescription_tab, bg="#E1F5FE")
# # # # # # # # # #         btn_frame.pack(pady=5)
# # # # # # # # # #         tk.Button(btn_frame, text="Add", bg="#4CAF50", fg="white", command=self.add_prescription).pack(side="left", padx=5)
# # # # # # # # # #         tk.Button(btn_frame, text="Update", bg="#FFB300", fg="black", command=self.update_prescription).pack(side="left", padx=5)
# # # # # # # # # #         tk.Button(btn_frame, text="Delete", bg="#F44336", fg="white", command=self.delete_prescription).pack(side="left", padx=5)
# # # # # # # # # #         tk.Button(btn_frame, text="Clear", bg="#757575", fg="white", command=self.clear_prescription).pack(side="left", padx=5)
# # # # # # # # # #         tk.Button(btn_frame, text="Export to CSV", bg="#0288D1", fg="white", command=self.export_csv).pack(side="left", padx=5)

# # # # # # # # # #         # Search
# # # # # # # # # #         tk.Label(btn_frame, text="Search:", bg="#E1F5FE", font=("Arial", 10)).pack(side="left", padx=5)
# # # # # # # # # #         self.search_entry = tk.Entry(btn_frame, font=("Arial", 10))
# # # # # # # # # #         self.search_entry.pack(side="left", padx=5)
# # # # # # # # # #         tk.Button(btn_frame, text="Search", bg="#1976D2", fg="white", command=self.search_prescription).pack(side="left", padx=5)

# # # # # # # # # #         # Prescription Table
# # # # # # # # # #         self.prescription_tree = ttk.Treeview(self.prescription_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
# # # # # # # # # #         self.prescription_tree.heading("ID", text="ID")
# # # # # # # # # #         self.prescription_tree.heading("Patient", text="Patient")
# # # # # # # # # #         self.prescription_tree.heading("Medication", text="Medication")
# # # # # # # # # #         self.prescription_tree.heading("Dosage", text="Dosage")
# # # # # # # # # #         self.prescription_tree.heading("Doctor", text="Doctor")
# # # # # # # # # #         self.prescription_tree.heading("Date", text="Date")
# # # # # # # # # #         self.prescription_tree.pack(fill="both", expand=True, padx=10, pady=10)
# # # # # # # # # #         self.prescription_tree.bind("<<TreeviewSelect>>", self.select_prescription)

# # # # # # # # # #         self.load_prescriptions()

# # # # # # # # # #     def load_patients(self):
# # # # # # # # # #         for item in self.patient_tree.get_children():
# # # # # # # # # #             self.patient_tree.delete(item)
# # # # # # # # # #         conn = connect_db()
# # # # # # # # # #         if conn:
# # # # # # # # # #             cursor = conn.cursor()
# # # # # # # # # #             cursor.execute("SELECT PatientID, PatientName, Age, Gender, Phone FROM Patients")
# # # # # # # # # #             for row in cursor.fetchall():
# # # # # # # # # #                 self.patient_tree.insert("", "end", values=row)
# # # # # # # # # #             conn.close()

# # # # # # # # # #     def load_patient_combo(self):
# # # # # # # # # #         conn = connect_db()
# # # # # # # # # #         if conn:
# # # # # # # # # #             cursor = conn.cursor()
# # # # # # # # # #             cursor.execute("SELECT PatientID, PatientName FROM Patients")
# # # # # # # # # #             patients = [(row[0], row[1]) for row in cursor.fetchall()]
# # # # # # # # # #             self.patient_combo['values'] = [f"{pid} - {name}" for pid, name in patients]
# # # # # # # # # #             conn.close()

# # # # # # # # # #     def load_prescriptions(self):
# # # # # # # # # #         for item in self.prescription_tree.get_children():
# # # # # # # # # #             self.prescription_tree.delete(item)
# # # # # # # # # #         conn = connect_db()
# # # # # # # # # #         if conn:
# # # # # # # # # #             cursor = conn.cursor()
# # # # # # # # # #             cursor.execute("""
# # # # # # # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # # # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # # #             """)
# # # # # # # # # #             for row in cursor.fetchall():
# # # # # # # # # #                 self.prescription_tree.insert("", "end", values=row)
# # # # # # # # # #             conn.close()

# # # # # # # # # #     def add_patient(self):
# # # # # # # # # #         name, age, gender, phone = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get()
# # # # # # # # # #         if not all([name, age, gender, phone]):
# # # # # # # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # # # # # # #             return
# # # # # # # # # #         if not re.match(r'^\d{10,15}$', phone):
# # # # # # # # # #             messagebox.showerror("Error", "Phone must be 10-15 digits!")
# # # # # # # # # #             return
# # # # # # # # # #         try:
# # # # # # # # # #             age = int(age)
# # # # # # # # # #         except:
# # # # # # # # # #             messagebox.showerror("Error", "Age must be a number!")
# # # # # # # # # #             return

# # # # # # # # # #         conn = connect_db()
# # # # # # # # # #         if conn:
# # # # # # # # # #             cursor = conn.cursor()
# # # # # # # # # #             cursor.execute("INSERT INTO Patients (PatientName, Age, Gender, Phone) VALUES (?, ?, ?, ?)", (name, age, gender, phone))
# # # # # # # # # #             conn.commit()
# # # # # # # # # #             conn.close()
# # # # # # # # # #             self.load_patients()
# # # # # # # # # #             self.load_patient_combo()
# # # # # # # # # #             self.clear_patient()
# # # # # # # # # #             messagebox.showinfo("Success", "Patient added!")

# # # # # # # # # #     def delete_patient(self):
# # # # # # # # # #         selected = self.patient_tree.selection()
# # # # # # # # # #         if not selected:
# # # # # # # # # #             messagebox.showwarning("Error", "Select a patient!")
# # # # # # # # # #             return
# # # # # # # # # #         patient_id = self.patient_tree.item(selected)["values"][0]
# # # # # # # # # #         conn = connect_db()
# # # # # # # # # #         if conn:
# # # # # # # # # #             cursor = conn.cursor()
# # # # # # # # # #             cursor.execute("DELETE FROM Prescriptions WHERE PatientID = ?", (patient_id,))
# # # # # # # # # #             cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
# # # # # # # # # #             conn.commit()
# # # # # # # # # #             conn.close()
# # # # # # # # # #             self.load_patients()
# # # # # # # # # #             self.load_patient_combo()
# # # # # # # # # #             self.clear_patient()
# # # # # # # # # #             messagebox.showinfo("Success", "Patient deleted!")

# # # # # # # # # #     def add_prescription(self):
# # # # # # # # # #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# # # # # # # # # #         if not all([patient, medication, dosage, doctor]):
# # # # # # # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # # # # # # #             return
# # # # # # # # # #         patient_id = patient.split(" - ")[0]
# # # # # # # # # #         conn = connect_db()
# # # # # # # # # #         if conn:
# # # # # # # # # #             cursor = conn.cursor()
# # # # # # # # # #             cursor.execute("INSERT INTO Prescriptions (PatientID, Medication, Dosage, Doctor, PrescriptionDate) VALUES (?, ?, ?, ?, ?)",
# # # # # # # # # #                            (patient_id, medication, dosage, doctor, datetime.date.today()))
# # # # # # # # # #             conn.commit()
# # # # # # # # # #             conn.close()
# # # # # # # # # #             self.load_prescriptions()
# # # # # # # # # #             self.clear_prescription()
# # # # # # # # # #             messagebox.showinfo("Success", "Prescription added!")

# # # # # # # # # #     def update_prescription(self):
# # # # # # # # # #         selected = self.prescription_tree.selection()
# # # # # # # # # #         if not selected:
# # # # # # # # # #             messagebox.showwarning("Error", "Select a prescription!")
# # # # # # # # # #             return
# # # # # # # # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # # # # # # # #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# # # # # # # # # #         if not all([patient, medication, dosage, doctor]):
# # # # # # # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # # # # # # #             return
# # # # # # # # # #         patient_id = patient.split(" - ")[0]
# # # # # # # # # #         conn = connect_db()
# # # # # # # # # #         if conn:
# # # # # # # # # #             cursor = conn.cursor()
# # # # # # # # # #             cursor.execute("UPDATE Prescriptions SET PatientID = ?, Medication = ?, Dosage = ?, Doctor = ? WHERE PrescriptionID = ?",
# # # # # # # # # #                            (patient_id, medication, dosage, doctor, prescription_id))
# # # # # # # # # #             conn.commit()
# # # # # # # # # #             conn.close()
# # # # # # # # # #             self.load_prescriptions()
# # # # # # # # # #             self.clear_prescription()
# # # # # # # # # #             messagebox.showinfo("Success", "Prescription updated!")

# # # # # # # # # #     def delete_prescription(self):
# # # # # # # # # #         selected = self.prescription_tree.selection()
# # # # # # # # # #         if not selected:
# # # # # # # # # #             messagebox.showwarning("Error", "Select a prescription!")
# # # # # # # # # #             return
# # # # # # # # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # # # # # # # #         conn = connect_db()
# # # # # # # # # #         if conn:
# # # # # # # # # #             cursor = conn.cursor()
# # # # # # # # # #             cursor.execute("DELETE FROM Prescriptions WHERE PrescriptionID = ?", (prescription_id,))
# # # # # # # # # #             conn.commit()
# # # # # # # # # #             conn.close()
# # # # # # # # # #             self.load_prescriptions()
# # # # # # # # # #             self.clear_prescription()
# # # # # # # # # #             messagebox.showinfo("Success", "Prescription deleted!")

# # # # # # # # # #     def search_prescription(self):
# # # # # # # # # #         search_term = self.search_entry.get()
# # # # # # # # # #         for item in self.prescription_tree.get_children():
# # # # # # # # # #             self.prescription_tree.delete(item)
# # # # # # # # # #         conn = connect_db()
# # # # # # # # # #         if conn:
# # # # # # # # # #             cursor = conn.cursor()
# # # # # # # # # #             cursor.execute("""
# # # # # # # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # # # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # # #                 WHERE pt.PatientName LIKE ? OR p.PrescriptionID = ?
# # # # # # # # # #             """, (f"%{search_term}%", search_term))
# # # # # # # # # #             for row in cursor.fetchall():
# # # # # # # # # #                 self.prescription_tree.insert("", "end", values=row)
# # # # # # # # # #             conn.close()

# # # # # # # # # #     def export_csv(self):
# # # # # # # # # #         conn = connect_db()
# # # # # # # # # #         if conn:
# # # # # # # # # #             cursor = conn.cursor()
# # # # # # # # # #             cursor.execute("""
# # # # # # # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # # # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # # #             """)
# # # # # # # # # #             with open("prescriptions_export.csv", "w", newline="") as f:
# # # # # # # # # #                 writer = csv.writer(f)
# # # # # # # # # #                 writer.writerow(["ID", "Patient", "Medication", "Dosage", "Doctor", "Date"])
# # # # # # # # # #                 writer.writerows(cursor.fetchall())
# # # # # # # # # #             conn.close()
# # # # # # # # # #             messagebox.showinfo("Success", "Data exported to prescriptions_export.csv!")

# # # # # # # # # #     def select_patient(self, event):
# # # # # # # # # #         selected = self.patient_tree.selection()
# # # # # # # # # #         if selected:
# # # # # # # # # #             values = self.patient_tree.item(selected)["values"]
# # # # # # # # # #             self.clear_patient()
# # # # # # # # # #             self.p_name.insert(0, values[1])
# # # # # # # # # #             self.p_age.insert(0, values[2])
# # # # # # # # # #             self.p_gender.set(values[3])
# # # # # # # # # #             self.p_phone.insert(0, values[4])

# # # # # # # # # #     def select_prescription(self, event):
# # # # # # # # # #         selected = self.prescription_tree.selection()
# # # # # # # # # #         if selected:
# # # # # # # # # #             values = self.prescription_tree.item(selected)["values"]
# # # # # # # # # #             self.clear_prescription()
# # # # # # # # # #             self.patient_combo.set(values[1])
# # # # # # # # # #             self.medication.insert(0, values[2])
# # # # # # # # # #             self.dosage.insert(0, values[3])
# # # # # # # # # #             self.doctor.insert(0, values[4])

# # # # # # # # # #     def clear_patient(self):
# # # # # # # # # #         self.p_name.delete(0, tk.END)
# # # # # # # # # #         self.p_age.delete(0, tk.END)
# # # # # # # # # #         self.p_gender.set("")
# # # # # # # # # #         self.p_phone.delete(0, tk.END)

# # # # # # # # # #     def clear_prescription(self):
# # # # # # # # # #         self.patient_combo.set("")
# # # # # # # # # #         self.medication.delete(0, tk.END)
# # # # # # # # # #         self.dosage.delete(0, tk.END)
# # # # # # # # # #         self.doctor.delete(0, tk.END)

# # # # # # # # # # if __name__ == "__main__":
# # # # # # # # # #     root = tk.Tk()
# # # # # # # # # #     app = PrescriptionSystem(root)
# # # # # # # # # #     root.mainloop()



# # # # # # # # # import tkinter as tk
# # # # # # # # # from tkinter import ttk, messagebox
# # # # # # # # # import customtkinter as ctk
# # # # # # # # # import pyodbc
# # # # # # # # # from PIL import Image, ImageTk
# # # # # # # # # import datetime
# # # # # # # # # import csv
# # # # # # # # # from reportlab.lib.pagesizes import letter
# # # # # # # # # from reportlab.pdfgen import canvas
# # # # # # # # # import re

# # # # # # # # # # Database connection
# # # # # # # # # def connect_db():
# # # # # # # # #     try:
# # # # # # # # #         return pyodbc.connect(
# # # # # # # # #             'DRIVER={ODBC Driver 17 for SQL Server};'
# # # # # # # # #             'SERVER=localhost;'  # Replace with your SQL Server name
# # # # # # # # #             'DATABASE=PrescriptionDB;'
# # # # # # # # #             'Trusted_Connection=yes;'
# # # # # # # # #         )
# # # # # # # # #     except Exception as e:
# # # # # # # # #         messagebox.showerror("Error", f"Database connection failed: {str(e)}")
# # # # # # # # #         return None

# # # # # # # # # # Main Application
# # # # # # # # # class PrescriptionSystem:
# # # # # # # # #     def __init__(self, root):
# # # # # # # # #         ctk.set_appearance_mode("light")
# # # # # # # # #         ctk.set_default_color_theme("blue")
# # # # # # # # #         self.root = root
# # # # # # # # #         self.root.title("Digital Prescription System")
# # # # # # # # #         self.root.geometry("1000x650")
# # # # # # # # #         self.root.configure(bg="#E0F7FA")  # Light cyan background

# # # # # # # # #         # Welcome Page
# # # # # # # # #         self.show_welcome()

# # # # # # # # #     def show_welcome(self):
# # # # # # # # #         self.frame = ctk.CTkFrame(self.root, fg_color=("#4FC3F7", "#0288D1"))  # Gradient blue
# # # # # # # # #         self.frame.pack(fill="both", expand=True)

# # # # # # # # #         try:
# # # # # # # # #             img = Image.open("medical_logo.png")  # Replace with your image path
# # # # # # # # #             img = img.resize((200, 200), Image.LANCZOS)
# # # # # # # # #             self.photo = ImageTk.PhotoImage(img)
# # # # # # # # #             ctk.CTkLabel(self.frame, image=self.photo, text="").pack(pady=20)
# # # # # # # # #         except:
# # # # # # # # #             ctk.CTkLabel(self.frame, text="[Image Not Found]", text_color="red").pack(pady=20)

# # # # # # # # #         ctk.CTkLabel(self.frame, text="Digital Prescription System", font=("Roboto", 28, "bold"), text_color="white").pack(pady=10)
# # # # # # # # #         ctk.CTkButton(self.frame, text="Enter System", font=("Roboto", 16), fg_color="#0288D1", hover_color="#01579B", command=self.show_main).pack(pady=20)

# # # # # # # # #     def show_main(self):
# # # # # # # # #         self.frame.destroy()

# # # # # # # # #         # Main Frame with Tabs
# # # # # # # # #         self.frame = ctk.CTkFrame(self.root, fg_color="#E0F7FA")
# # # # # # # # #         self.frame.pack(fill="both", expand=True)

# # # # # # # # #         self.notebook = ctk.CTkTabview(self.frame, fg_color="#FFFFFF", segmented_button_selected_color="#0288D1")
# # # # # # # # #         self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

# # # # # # # # #         # Patient Tab
# # # # # # # # #         self.patient_tab = self.notebook.add("Patients")
# # # # # # # # #         self.setup_patient_tab()

# # # # # # # # #         # Prescription Tab
# # # # # # # # #         self.prescription_tab = self.notebook.add("Prescriptions")
# # # # # # # # #         self.setup_prescription_tab()

# # # # # # # # #     def setup_patient_tab(self):
# # # # # # # # #         # Form
# # # # # # # # #         form = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
# # # # # # # # #         form.pack(pady=10, padx=10, fill="x")

# # # # # # # # #         ctk.CTkLabel(form, text="Name:", font=("Roboto", 12)).grid(row=0, column=0, padx=5, pady=5, sticky="e")
# # # # # # # # #         self.p_name = ctk.CTkEntry(form, font=("Roboto", 12), width=200)
# # # # # # # # #         self.p_name.grid(row=0, column=1, padx=5, pady=5)

# # # # # # # # #         ctk.CTkLabel(form, text="Age:", font=("Roboto", 12)).grid(row=1, column=0, padx=5, pady=5, sticky="e")
# # # # # # # # #         self.p_age = ctk.CTkEntry(form, font=("Roboto", 12), width=200)
# # # # # # # # #         self.p_age.grid(row=1, column=1, padx=5, pady=5)

# # # # # # # # #         ctk.CTkLabel(form, text="Gender:", font=("Roboto", 12)).grid(row=2, column=0, padx=5, pady=5, sticky="e")
# # # # # # # # #         self.p_gender = ctk.CTkComboBox(form, values=["Male", "Female", "Other"], font=("Roboto", 12), width=200)
# # # # # # # # #         self.p_gender.grid(row=2, column=1, padx=5, pady=5)

# # # # # # # # #         ctk.CTkLabel(form, text="Phone:", font=("Roboto", 12)).grid(row=3, column=0, padx=5, pady=5, sticky="e")
# # # # # # # # #         self.p_phone = ctk.CTkEntry(form, font=("Roboto", 12), width=200)
# # # # # # # # #         self.p_phone.grid(row=3, column=1, padx=5, pady=5)

# # # # # # # # #         ctk.CTkLabel(form, text="Address:", font=("Roboto", 12)).grid(row=4, column=0, padx=5, pady=5, sticky="e")
# # # # # # # # #         self.p_address = ctk.CTkEntry(form, font=("Roboto", 12), width=200)
# # # # # # # # #         self.p_address.grid(row=4, column=1, padx=5, pady=5)

# # # # # # # # #         # Buttons
# # # # # # # # #         btn_frame = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
# # # # # # # # #         btn_frame.pack(pady=5)
# # # # # # # # #         ctk.CTkButton(btn_frame, text="Add Patient", font=("Roboto", 12), fg_color="#4CAF50", hover_color="#388E3C", command=self.add_patient).pack(side="left", padx=5)
# # # # # # # # #         ctk.CTkButton(btn_frame, text="Update Patient", font=("Roboto", 12), fg_color="#FFB300", hover_color="#F57C00", command=self.update_patient).pack(side="left", padx=5)
# # # # # # # # #         ctk.CTkButton(btn_frame, text="Delete Patient", font=("Roboto", 12), fg_color="#F44336", hover_color="#D32F2F", command=self.delete_patient).pack(side="left", padx=5)
# # # # # # # # #         ctk.CTkButton(btn_frame, text="Clear", font=("Roboto", 12), fg_color="#757575", hover_color="#616161", command=self.clear_patient).pack(side="left", padx=5)

# # # # # # # # #         # Patient Table
# # # # # # # # #         self.patient_tree = ttk.Treeview(self.patient_tab, columns=("ID", "Name", "Age", "Gender", "Phone", "Address"), show="headings")
# # # # # # # # #         self.patient_tree.heading("ID", text="ID")
# # # # # # # # #         self.patient_tree.heading("Name", text="Name")
# # # # # # # # #         self.patient_tree.heading("Age", text="Age")
# # # # # # # # #         self.patient_tree.heading("Gender", text="Gender")
# # # # # # # # #         self.patient_tree.heading("Phone", text="Phone")
# # # # # # # # #         self.patient_tree.heading("Address", text="Address")
# # # # # # # # #         self.patient_tree.pack(fill="both", expand=True, padx=10, pady=10)
# # # # # # # # #         self.patient_tree.bind("<<TreeviewSelect>>", self.select_patient)

# # # # # # # # #         self.load_patients()

# # # # # # # # #     def setup_prescription_tab(self):
# # # # # # # # #         # Form
# # # # # # # # #         form = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# # # # # # # # #         form.pack(pady=10, padx=10, fill="x")

# # # # # # # # #         ctk.CTkLabel(form, text="Patient:", font=("Roboto", 12)).grid(row=0, column=0, padx=5, pady=5, sticky="e")
# # # # # # # # #         self.patient_combo = ctk.CTkComboBox(form, font=("Roboto", 12), width=200)
# # # # # # # # #         self.patient_combo.grid(row=0, column=1, padx=5, pady=5)
# # # # # # # # #         self.load_patient_combo()

# # # # # # # # #         ctk.CTkLabel(form, text="Medication:", font=("Roboto", 12)).grid(row=1, column=0, padx=5, pady=5, sticky="e")
# # # # # # # # #         self.medication = ctk.CTkEntry(form, font=("Roboto", 12), width=200)
# # # # # # # # #         self.medication.grid(row=1, column=1, padx=5, pady=5)

# # # # # # # # #         ctk.CTkLabel(form, text="Dosage:", font=("Roboto", 12)).grid(row=2, column=0, padx=5, pady=5, sticky="e")
# # # # # # # # #         self.dosage = ctk.CTkEntry(form, font=("Roboto", 12), width=200)
# # # # # # # # #         self.dosage.grid(row=2, column=1, padx=5, pady=5)

# # # # # # # # #         ctk.CTkLabel(form, text="Doctor:", font=("Roboto", 12)).grid(row=3, column=0, padx=5, pady=5, sticky="e")
# # # # # # # # #         self.doctor = ctk.CTkEntry(form, font=("Roboto", 12), width=200)
# # # # # # # # #         self.doctor.grid(row=3, column=1, padx=5, pady=5)

# # # # # # # # #         # Buttons
# # # # # # # # #         btn_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# # # # # # # # #         btn_frame.pack(pady=5)
# # # # # # # # #         ctk.CTkButton(btn_frame, text="Add Prescription", font=("Roboto", 12), fg_color="#4CAF50", hover_color="#388E3C", command=self.add_prescription).pack(side="left", padx=5)
# # # # # # # # #         ctk.CTkButton(btn_frame, text="Update Prescription", font=("Roboto", 12), fg_color="#FFB300", hover_color="#F57C00", command=self.update_prescription).pack(side="left", padx=5)
# # # # # # # # #         ctk.CTkButton(btn_frame, text="Delete Prescription", font=("Roboto", 12), fg_color="#F44336", hover_color="#D32F2F", command=self.delete_prescription).pack(side="left", padx=5)
# # # # # # # # #         ctk.CTkButton(btn_frame, text="Clear", font=("Roboto", 12), fg_color="#757575", hover_color="#616161", command=self.clear_prescription).pack(side="left", padx=5)
# # # # # # # # #         ctk.CTkButton(btn_frame, text="Export CSV", font=("Roboto", 12), fg_color="#0288D1", hover_color="#01579B", command=self.export_csv).pack(side="left", padx=5)
# # # # # # # # #         ctk.CTkButton(btn_frame, text="Export PDF", font=("Roboto", 12), fg_color="#0288D1", hover_color="#01579B", command=self.export_pdf).pack(side="left", padx=5)

# # # # # # # # #         # Search
# # # # # # # # #         search_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# # # # # # # # #         search_frame.pack(pady=5)
# # # # # # # # #         ctk.CTkLabel(search_frame, text="Search:", font=("Roboto", 12)).pack(side="left", padx=5)
# # # # # # # # #         self.search_entry = ctk.CTkEntry(search_frame, font=("Roboto", 12), width=150)
# # # # # # # # #         self.search_entry.pack(side="left", padx=5)
# # # # # # # # #         ctk.CTkButton(search_frame, text="Search", font=("Roboto", 12), fg_color="#1976D2", hover_color="#1565C0", command=self.search_prescription).pack(side="left", padx=5)

# # # # # # # # #         # Prescription Table
# # # # # # # # #         self.prescription_tree = ttk.Treeview(self.prescription_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
# # # # # # # # #         self.prescription_tree.heading("ID", text="ID")
# # # # # # # # #         self.prescription_tree.heading("Patient", text="Patient")
# # # # # # # # #         self.prescription_tree.heading("Medication", text="Medication")
# # # # # # # # #         self.prescription_tree.heading("Dosage", text="Dosage")
# # # # # # # # #         self.prescription_tree.heading("Doctor", text="Doctor")
# # # # # # # # #         self.prescription_tree.heading("Date", text="Date")
# # # # # # # # #         self.prescription_tree.pack(fill="both", expand=True, padx=10, pady=10)
# # # # # # # # #         self.prescription_tree.bind("<<TreeviewSelect>>", self.select_prescription)

# # # # # # # # #         self.load_prescriptions()

# # # # # # # # #     def load_patients(self):
# # # # # # # # #         for item in self.patient_tree.get_children():
# # # # # # # # #             self.patient_tree.delete(item)
# # # # # # # # #         conn = connect_db()
# # # # # # # # #         if conn:
# # # # # # # # #             cursor = conn.cursor()
# # # # # # # # #             cursor.execute("SELECT PatientID, PatientName, Age, Gender, Phone, Address FROM Patients")
# # # # # # # # #             for row in cursor.fetchall():
# # # # # # # # #                 self.patient_tree.insert("", "end", values=row)
# # # # # # # # #             conn.close()

# # # # # # # # #     def load_patient_combo(self):
# # # # # # # # #         conn = connect_db()
# # # # # # # # #         if conn:
# # # # # # # # #             cursor = conn.cursor()
# # # # # # # # #             cursor.execute("SELECT PatientID, PatientName FROM Patients")
# # # # # # # # #             patients = [(row[0], row[1]) for row in cursor.fetchall()]
# # # # # # # # #             self.patient_combo.configure(values=[f"{pid} - {name}" for pid, name in patients])
# # # # # # # # #             conn.close()

# # # # # # # # #     def load_prescriptions(self):
# # # # # # # # #         for item in self.prescription_tree.get_children():
# # # # # # # # #             self.prescription_tree.delete(item)
# # # # # # # # #         conn = connect_db()
# # # # # # # # #         if conn:
# # # # # # # # #             cursor = conn.cursor()
# # # # # # # # #             cursor.execute("""
# # # # # # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # #             """)
# # # # # # # # #             for row in cursor.fetchall():
# # # # # # # # #                 self.prescription_tree.insert("", "end", values=row)
# # # # # # # # #             conn.close()

# # # # # # # # #     def add_patient(self):
# # # # # # # # #         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
# # # # # # # # #         if not all([name, age, gender, phone, address]):
# # # # # # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # # # # # #             return
# # # # # # # # #         if not re.match(r'^\d{10,15}$', phone):
# # # # # # # # #             messagebox.showerror("Error", "Phone must be 10-15 digits!")
# # # # # # # # #             return
# # # # # # # # #         try:
# # # # # # # # #             age = int(age)
# # # # # # # # #             if age <= 0 or age > 120:
# # # # # # # # #                 raise ValueError
# # # # # # # # #         except:
# # # # # # # # #             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
# # # # # # # # #             return

# # # # # # # # #         conn = connect_db()
# # # # # # # # #         if conn:
# # # # # # # # #             cursor = conn.cursor()
# # # # # # # # #             cursor.execute("INSERT INTO Patients (PatientName, Age, Gender, Phone, Address) VALUES (?, ?, ?, ?, ?)", (name, age, gender, phone, address))
# # # # # # # # #             conn.commit()
# # # # # # # # #             conn.close()
# # # # # # # # #             self.load_patients()
# # # # # # # # #             self.load_patient_combo()
# # # # # # # # #             self.clear_patient()
# # # # # # # # #             messagebox.showinfo("Success", "Patient added!")

# # # # # # # # #     def update_patient(self):
# # # # # # # # #         selected = self.patient_tree.selection()
# # # # # # # # #         if not selected:
# # # # # # # # #             messagebox.showwarning("Error", "Select a patient!")
# # # # # # # # #             return
# # # # # # # # #         patient_id = self.patient_tree.item(selected)["values"][0]
# # # # # # # # #         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
# # # # # # # # #         if not all([name, age, gender, phone, address]):
# # # # # # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # # # # # #             return
# # # # # # # # #         if not re.match(r'^\d{10,15}$', phone):
# # # # # # # # #             messagebox.showerror("Error", "Phone must be 10-15 digits!")
# # # # # # # # #             return
# # # # # # # # #         try:
# # # # # # # # #             age = int(age)
# # # # # # # # #             if age <= 0 or age > 120:
# # # # # # # # #                 raise ValueError
# # # # # # # # #         except:
# # # # # # # # #             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
# # # # # # # # #             return

# # # # # # # # #         conn = connect_db()
# # # # # # # # #         if conn:
# # # # # # # # #             cursor = conn.cursor()
# # # # # # # # #             cursor.execute("UPDATE Patients SET PatientName = ?, Age = ?, Gender = ?, Phone = ?, Address = ? WHERE PatientID = ?",
# # # # # # # # #                            (name, age, gender, phone, address, patient_id))
# # # # # # # # #             conn.commit()
# # # # # # # # #             conn.close()
# # # # # # # # #             self.load_patients()
# # # # # # # # #             self.load_patient_combo()
# # # # # # # # #             self.clear_patient()
# # # # # # # # #             messagebox.showinfo("Success", "Patient updated!")

# # # # # # # # #     def delete_patient(self):
# # # # # # # # #         selected = self.patient_tree.selection()
# # # # # # # # #         if not selected:
# # # # # # # # #             messagebox.showwarning("Error", "Select a patient!")
# # # # # # # # #             return
# # # # # # # # #         patient_id = self.patient_tree.item(selected)["values"][0]
# # # # # # # # #         conn = connect_db()
# # # # # # # # #         if conn:
# # # # # # # # #             cursor = conn.cursor()
# # # # # # # # #             cursor.execute("DELETE FROM Prescriptions WHERE PatientID = ?", (patient_id,))
# # # # # # # # #             cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
# # # # # # # # #             conn.commit()
# # # # # # # # #             conn.close()
# # # # # # # # #             self.load_patients()
# # # # # # # # #             self.load_patient_combo()
# # # # # # # # #             self.clear_patient()
# # # # # # # # #             messagebox.showinfo("Success", "Patient deleted!")

# # # # # # # # #     def add_prescription(self):
# # # # # # # # #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# # # # # # # # #         if not all([patient, medication, dosage, doctor]):
# # # # # # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # # # # # #             return
# # # # # # # # #         patient_id = patient.split(" - ")[0]
# # # # # # # # #         conn = connect_db()
# # # # # # # # #         if conn:
# # # # # # # # #             cursor = conn.cursor()
# # # # # # # # #             cursor.execute("INSERT INTO Prescriptions (PatientID, Medication, Dosage, Doctor, PrescriptionDate) VALUES (?, ?, ?, ?, ?)",
# # # # # # # # #                            (patient_id, medication, dosage, doctor, datetime.date.today()))
# # # # # # # # #             conn.commit()
# # # # # # # # #             conn.close()
# # # # # # # # #             self.load_prescriptions()
# # # # # # # # #             self.clear_prescription()
# # # # # # # # #             messagebox.showinfo("Success", "Prescription added!")

# # # # # # # # #     def update_prescription(self):
# # # # # # # # #         selected = self.prescription_tree.selection()
# # # # # # # # #         if not selected:
# # # # # # # # #             messagebox.showwarning("Error", "Select a prescription!")
# # # # # # # # #             return
# # # # # # # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # # # # # # #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# # # # # # # # #         if not all([patient, medication, dosage, doctor]):
# # # # # # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # # # # # #             return
# # # # # # # # #         patient_id = patient.split(" - ")[0]
# # # # # # # # #         conn = connect_db()
# # # # # # # # #         if conn:
# # # # # # # # #             cursor = conn.cursor()
# # # # # # # # #             cursor.execute("UPDATE Prescriptions SET PatientID = ?, Medication = ?, Dosage = ?, Doctor = ? WHERE PrescriptionID = ?",
# # # # # # # # #                            (patient_id, medication, dosage, doctor, prescription_id))
# # # # # # # # #             conn.commit()
# # # # # # # # #             conn.close()
# # # # # # # # #             self.load_prescriptions()
# # # # # # # # #             self.clear_prescription()
# # # # # # # # #             messagebox.showinfo("Success", "Prescription updated!")

# # # # # # # # #     def delete_prescription(self):
# # # # # # # # #         selected = self.prescription_tree.selection()
# # # # # # # # #         if not selected:
# # # # # # # # #             messagebox.showwarning("Error", "Select a prescription!")
# # # # # # # # #             return
# # # # # # # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # # # # # # #         conn = connect_db()
# # # # # # # # #         if conn:
# # # # # # # # #             cursor = conn.cursor()
# # # # # # # # #             cursor.execute("DELETE FROM Prescriptions WHERE PrescriptionID = ?", (prescription_id,))
# # # # # # # # #             conn.commit()
# # # # # # # # #             conn.close()
# # # # # # # # #             self.load_prescriptions()
# # # # # # # # #             self.clear_prescription()
# # # # # # # # #             messagebox.showinfo("Success", "Prescription deleted!")

# # # # # # # # #     def search_prescription(self):
# # # # # # # # #         search_term = self.search_entry.get()
# # # # # # # # #         for item in self.prescription_tree.get_children():
# # # # # # # # #             self.prescription_tree.delete(item)
# # # # # # # # #         conn = connect_db()
# # # # # # # # #         if conn:
# # # # # # # # #             cursor = conn.cursor()
# # # # # # # # #             cursor.execute("""
# # # # # # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # #                 WHERE pt.PatientName LIKE ? OR p.PrescriptionID = ?
# # # # # # # # #             """, (f"%{search_term}%", search_term))
# # # # # # # # #             for row in cursor.fetchall():
# # # # # # # # #                 self.prescription_tree.insert("", "end", values=row)
# # # # # # # # #             conn.close()

# # # # # # # # #     def export_csv(self):
# # # # # # # # #         conn = connect_db()
# # # # # # # # #         if conn:
# # # # # # # # #             cursor = conn.cursor()
# # # # # # # # #             cursor.execute("""
# # # # # # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # #             """)
# # # # # # # # #             with open("prescriptions_export.csv", "w", newline="") as f:
# # # # # # # # #                 writer = csv.writer(f)
# # # # # # # # #                 writer.writerow(["ID", "Patient", "Medication", "Dosage", "Doctor", "Date"])
# # # # # # # # #                 writer.writerows(cursor.fetchall())
# # # # # # # # #             conn.close()
# # # # # # # # #             messagebox.showinfo("Success", "Exported to prescriptions_export.csv!")

# # # # # # # # #     def export_pdf(self):
# # # # # # # # #         conn = connect_db()
# # # # # # # # #         if conn:
# # # # # # # # #             cursor = conn.cursor()
# # # # # # # # #             cursor.execute("""
# # # # # # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # # # # #             """)
# # # # # # # # #             c = canvas.Canvas("prescriptions_export.pdf", pagesize=letter)
# # # # # # # # #             c.setFont("Helvetica", 12)
# # # # # # # # #             c.drawString(50, 750, "Digital Prescription System - Report")
# # # # # # # # #             c.drawString(50, 730, f"Generated on: {datetime.date.today()}")
# # # # # # # # #             y = 700
# # # # # # # # #             c.drawString(50, y, "ID | Patient | Medication | Dosage | Doctor | Date")
# # # # # # # # #             y -= 20
# # # # # # # # #             for row in cursor.fetchall():
# # # # # # # # #                 c.drawString(50, y, f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]}")
# # # # # # # # #                 y -= 20
# # # # # # # # #                 if y < 50:
# # # # # # # # #                     c.showPage()
# # # # # # # # #                     c.setFont("Helvetica", 12)
# # # # # # # # #                     y = 750
# # # # # # # # #             c.save()
# # # # # # # # #             conn.close()
# # # # # # # # #             messagebox.showinfo("Success", "Exported to prescriptions_export.pdf!")

# # # # # # # # #     def select_patient(self, event):
# # # # # # # # #         selected = self.patient_tree.selection()
# # # # # # # # #         if selected:
# # # # # # # # #             values = self.patient_tree.item(selected)["values"]
# # # # # # # # #             self.clear_patient()
# # # # # # # # #             self.p_name.insert(0, values[1])
# # # # # # # # #             self.p_age.insert(0, values[2])
# # # # # # # # #             self.p_gender.set(values[3])
# # # # # # # # #             self.p_phone.insert(0, values[4])
# # # # # # # # #             self.p_address.insert(0, values[5])

# # # # # # # # #     def select_prescription(self, event):
# # # # # # # # #         selected = self.prescription_tree.selection()
# # # # # # # # #         if selected:
# # # # # # # # #             values = self.prescription_tree.item(selected)["values"]
# # # # # # # # #             self.clear_prescription()
# # # # # # # # #             self.patient_combo.set(values[1])
# # # # # # # # #             self.medication.insert(0, values[2])
# # # # # # # # #             self.dosage.insert(0, values[3])
# # # # # # # # #             self.doctor.insert(0, values[4])

# # # # # # # # #     def clear_patient(self):
# # # # # # # # #         self.p_name.delete(0, tk.END)
# # # # # # # # #         self.p_age.delete(0, tk.END)
# # # # # # # # #         self.p_gender.set("")
# # # # # # # # #         self.p_phone.delete(0, tk.END)
# # # # # # # # #         self.p_address.delete(0, tk.END)

# # # # # # # # #     def clear_prescription(self):
# # # # # # # # #         self.patient_combo.set("")
# # # # # # # # #         self.medication.delete(0, tk.END)
# # # # # # # # #         self.dosage.delete(0, tk.END)
# # # # # # # # #         self.doctor.delete(0, tk.END)

# # # # # # # # # if __name__ == "__main__":
# # # # # # # # #     root = ctk.CTk()
# # # # # # # # #     app = PrescriptionSystem(root)
# # # # # # # # #     root.mainloop()


# # import tkinter as tk
# # from tkinter import ttk, messagebox
# # import customtkinter as ctk
# # import pyodbc
# # from PIL import Image, ImageTk
# # import datetime
# # import csv
# # from reportlab.lib.pagesizes import letter
# # from reportlab.pdfgen import canvas
# # import re

# # # Database connection
# # def connect_db():
# #     try:
# #         return pyodbc.connect(
# #             'DRIVER={ODBC Driver 17 for SQL Server};'
# #             'SERVER=localhost;'  # Replace with your SQL Server name
# #             'DATABASE=PrescriptionDB;'
# #             'Trusted_Connection=yes;'
# #         )
# #     except Exception as e:
# #         messagebox.showerror("Error", f"Database connection failed: {str(e)}")
# #         return None

# # # Main Application
# # class PrescriptionSystem:
# #     def __init__(self, root):
# #         ctk.set_appearance_mode("light")
# #         ctk.set_default_color_theme("blue")
# #         self.root = root
# #         self.root.title("Digital Prescription System")
# #         self.root.geometry("1000x650")
# #         self.root.configure(bg="#E0F7FA")

# #         # Welcome Page
# #         self.show_welcome()

# #     def show_welcome(self):
# #         self.frame = ctk.CTkFrame(self.root, fg_color=("#4FC3F7", "#0288D1"))
# #         self.frame.pack(fill="both", expand=True)

# #         try:
# #             img = Image.open("medical_logo.png")
# #             img = img.resize((200, 200), Image.LANCZOS)
# #             self.photo = ImageTk.PhotoImage(img)
# #             ctk.CTkLabel(self.frame, image=self.photo, text="").pack(pady=20)
# #         except:
# #             ctk.CTkLabel(self.frame, text="[Image Not Found]", text_color="red").pack(pady=20)

# #         ctk.CTkLabel(self.frame, text="Digital Prescription System", font=("Roboto", 28, "bold"), text_color="white").pack(pady=10)
# #         ctk.CTkButton(self.frame, text="Enter System", font=("Roboto", 16), fg_color="#0288D1", hover_color="#01579B", command=self.show_main).pack(pady=20)

# #     def show_main(self):
# #         self.frame.destroy()
# #         self.frame = ctk.CTkFrame(self.root, fg_color="#E0F7FA")
# #         self.frame.pack(fill="both", expand=True)

# #         self.notebook = ctk.CTkTabview(self.frame, fg_color="#FFFFFF", segmented_button_selected_color="#0288D1")
# #         self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

# #         self.patient_tab = self.notebook.add("Patients")
# #         self.prescription_tab = self.notebook.add("Prescriptions")
# #         self.setup_patient_tab()
# #         self.setup_prescription_tab()

# #     def setup_patient_tab(self):
# #         form = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
# #         form.pack(pady=10, padx=10, fill="x")

# #         fields = [("Name:", "p_name"), ("Age:", "p_age"), ("Gender:", "p_gender", ["Male", "Female", "Other"]), ("Phone:", "p_phone"), ("Address:", "p_address")]
# #         for i, (label, attr, *values) in enumerate(fields):
# #             ctk.CTkLabel(form, text=label, font=("Roboto", 12)).grid(row=i, column=0, padx=5, pady=5, sticky="e")
# #             if values:
# #                 setattr(self, attr, ctk.CTkComboBox(form, values=values[0], font=("Roboto", 12), width=200))
# #             else:
# #                 setattr(self, attr, ctk.CTkEntry(form, font=("Roboto", 12), width=200))
# #             getattr(self, attr).grid(row=i, column=1, padx=5, pady=5)

# #         btn_frame = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
# #         btn_frame.pack(pady=5)
# #         buttons = [("Add Patient", "#4CAF50", "#388E3C", self.add_patient), ("Update Patient", "#FFB300", "#F57C00", self.update_patient),
# #                    ("Delete Patient", "#F44336", "#D32F2F", self.delete_patient), ("Clear", "#757575", "#616161", self.clear_patient)]
# #         for text, fg, hover, cmd in buttons:
# #             ctk.CTkButton(btn_frame, text=text, font=("Roboto", 12), fg_color=fg, hover_color=hover, command=cmd).pack(side="left", padx=5)

# #         self.patient_tree = ttk.Treeview(self.patient_tab, columns=("ID", "Name", "Age", "Gender", "Phone", "Address"), show="headings")
# #         for col in self.patient_tree["columns"]:
# #             self.patient_tree.heading(col, text=col)
# #         self.patient_tree.pack(fill="both", expand=True, padx=10, pady=10)
# #         self.patient_tree.bind("<<TreeviewSelect>>", self.select_patient)
# #         self.load_patients()

# #     def setup_prescription_tab(self):
# #         form = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# #         form.pack(pady=10, padx=10, fill="x")

# #         fields = [("Patient:", "patient_combo", None), ("Medication:", "medication"), ("Dosage:", "dosage"), ("Doctor:", "doctor")]
# #         for i, (label, attr, *values) in enumerate(fields):
# #             ctk.CTkLabel(form, text=label, font=("Roboto", 12)).grid(row=i, column=0, padx=5, pady=5, sticky="e")
# #             if label == "Patient:":
# #                 setattr(self, attr, ctk.CTkComboBox(form, font=("Roboto", 12), width=200))
# #             else:
# #                 setattr(self, attr, ctk.CTkEntry(form, font=("Roboto", 12), width=200))
# #             getattr(self, attr).grid(row=i, column=1, padx=5, pady=5)
# #         self.load_patient_combo()

# #         btn_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# #         btn_frame.pack(pady=5)
# #         buttons = [("Add Prescription", "#4CAF50", "#388E3C", self.add_prescription), ("Update Prescription", "#FFB300", "#F57C00", self.update_prescription),
# #                    ("Delete Prescription", "#F44336", "#D32F2F", self.delete_prescription), ("Clear", "#757575", "#616161", self.clear_prescription),
# #                    ("Export CSV", "#0288D1", "#01579B", self.export_csv), ("Export PDF", "#0288D1", "#01579B", self.export_pdf)]
# #         for text, fg, hover, cmd in buttons:
# #             ctk.CTkButton(btn_frame, text=text, font=("Roboto", 12), fg_color=fg, hover_color=hover, command=cmd).pack(side="left", padx=5)

# #         search_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# #         search_frame.pack(pady=5)
# #         ctk.CTkLabel(search_frame, text="Search:", font=("Roboto", 12)).pack(side="left", padx=5)
# #         self.search_entry = ctk.CTkEntry(search_frame, font=("Roboto", 12), width=150)
# #         self.search_entry.pack(side="left", padx=5)
# #         ctk.CTkButton(search_frame, text="Search", font=("Roboto", 12), fg_color="#1976D2", hover_color="#1565C0", command=self.search_prescription).pack(side="left", padx=5)

# #         self.prescription_tree = ttk.Treeview(self.prescription_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
# #         for col in self.prescription_tree["columns"]:
# #             self.prescription_tree.heading(col, text=col)
# #         self.prescription_tree.pack(fill="both", expand=True, padx=10, pady=10)
# #         self.prescription_tree.bind("<<TreeviewSelect>>", self.select_prescription)
# #         self.load_prescriptions()

# #     def load_patients(self):
# #         for item in self.patient_tree.get_children():
# #             self.patient_tree.delete(item)
# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             cursor.execute("SELECT PatientID, PatientName, Age, Gender, Phone, Address FROM Patients")
# #             for row in cursor.fetchall():
# #                 self.patient_tree.insert("", "end", values=row)
# #             conn.close()

# #     def load_patient_combo(self):
# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             cursor.execute("SELECT PatientID, PatientName FROM Patients")
# #             patients = [(row[0], row[1]) for row in cursor.fetchall()]
# #             self.patient_combo.configure(values=[f"{pid} - {name}" for pid, name in patients])
# #             conn.close()

# #     def load_prescriptions(self):
# #         for item in self.prescription_tree.get_children():
# #             self.prescription_tree.delete(item)
# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             cursor.execute("""
# #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# #             """)
# #             for row in cursor.fetchall():
# #                 self.prescription_tree.insert("", "end", values=row)
# #             conn.close()

# #     def add_patient(self):
# #         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
# #         if not all([name, age, gender, phone, address]):
# #             messagebox.showwarning("Error", "Fill all fields!")
# #             return
# #         if not re.match(r'^\d{10,15}$', phone):
# #             messagebox.showerror("Error", "Phone must be 10-15 digits!")
# #             return
# #         try:
# #             age = int(age)
# #             if age <= 0 or age > 120:
# #                 raise ValueError
# #         except:
# #             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
# #             return

# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             cursor.execute("INSERT INTO Patients (PatientName, Age, Gender, Phone, Address) VALUES (?, ?, ?, ?, ?)", (name, age, gender, phone, address))
# #             conn.commit()
# #             conn.close()
# #             self.load_patients()
# #             self.load_patient_combo()
# #             self.clear_patient()
# #             messagebox.showinfo("Success", "Patient added!")

# #     def update_patient(self):
# #         selected = self.patient_tree.selection()
# #         if not selected:
# #             messagebox.showwarning("Error", "Select a patient!")
# #             return
# #         patient_id = self.patient_tree.item(selected)["values"][0]
# #         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
# #         if not all([name, age, gender, phone, address]):
# #             messagebox.showwarning("Error", "Fill all fields!")
# #             return
# #         if not re.match(r'^\d{10,15}$', phone):
# #             messagebox.showerror("Error", "Phone must be 10-15 digits!")
# #             return
# #         try:
# #             age = int(age)
# #             if age <= 0 or age > 120:
# #                 raise ValueError
# #         except:
# #             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
# #             return

# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             cursor.execute("UPDATE Patients SET PatientName = ?, Age = ?, Gender = ?, Phone = ?, Address = ? WHERE PatientID = ?",
# #                            (name, age, gender, phone, address, patient_id))
# #             conn.commit()
# #             conn.close()
# #             self.load_patients()
# #             self.load_patient_combo()
# #             self.clear_patient()
# #             messagebox.showinfo("Success", "Patient updated!")

# #     def delete_patient(self):
# #         selected = self.patient_tree.selection()
# #         if not selected:
# #             messagebox.showwarning("Error", "Select a patient!")
# #             return
# #         patient_id = self.patient_tree.item(selected)["values"][0]
# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             cursor.execute("DELETE FROM Prescriptions WHERE PatientID = ?", (patient_id,))
# #             cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
# #             conn.commit()
# #             conn.close()
# #             self.load_patients()
# #             self.load_patient_combo()
# #             self.clear_patient()
# #             messagebox.showinfo("Success", "Patient deleted!")

# #     def add_prescription(self):
# #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# #         if not all([patient, medication, dosage, doctor]):
# #             messagebox.showwarning("Error", "Fill all fields!")
# #             return
# #         patient_id = patient.split(" - ")[0]
# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             cursor.execute("INSERT INTO Prescriptions (PatientID, Medication, Dosage, Doctor, PrescriptionDate) VALUES (?, ?, ?, ?, ?)",
# #                            (patient_id, medication, dosage, doctor, datetime.date.today()))
# #             conn.commit()
# #             conn.close()
# #             self.load_prescriptions()
# #             self.clear_prescription()
# #             messagebox.showinfo("Success", "Prescription added!")

# #     def update_prescription(self):
# #         selected = self.prescription_tree.selection()
# #         if not selected:
# #             messagebox.showwarning("Error", "Select a prescription!")
# #             return
# #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# #         if not all([patient, medication, dosage, doctor]):
# #             messagebox.showwarning("Error", "Fill all fields!")
# #             return
# #         patient_id = patient.split(" - ")[0]
# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             cursor.execute("UPDATE Prescriptions SET PatientID = ?, Medication = ?, Dosage = ?, Doctor = ? WHERE PrescriptionID = ?",
# #                            (patient_id, medication, dosage, doctor, prescription_id))
# #             conn.commit()
# #             conn.close()
# #             self.load_prescriptions()
# #             self.clear_prescription()
# #             messagebox.showinfo("Success", "Prescription updated!")

# #     def delete_prescription(self):
# #         selected = self.prescription_tree.selection()
# #         if not selected:
# #             messagebox.showwarning("Error", "Select a prescription!")
# #             return
# #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             cursor.execute("DELETE FROM Prescriptions WHERE PrescriptionID = ?", (prescription_id,))
# #             conn.commit()
# #             conn.close()
# #             self.load_prescriptions()
# #             self.clear_prescription()
# #             messagebox.showinfo("Success", "Prescription deleted!")

# #     def search_prescription(self):
# #         search_term = self.search_entry.get()
# #         for item in self.prescription_tree.get_children():
# #             self.prescription_tree.delete(item)
# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             cursor.execute("""
# #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# #                 WHERE pt.PatientName LIKE ? OR p.PrescriptionID = ?
# #             """, (f"%{search_term}%", search_term))
# #             for row in cursor.fetchall():
# #                 self.prescription_tree.insert("", "end", values=row)
# #             conn.close()

# #     def export_csv(self):
# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             cursor.execute("""
# #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# #             """)
# #             with open("prescriptions_export.csv", "w", newline="") as f:
# #                 writer = csv.writer(f)
# #                 writer.writerow(["ID", "Patient", "Medication", "Dosage", "Doctor", "Date"])
# #                 writer.writerows(cursor.fetchall())
# #             conn.close()
# #             messagebox.showinfo("Success", "Exported to prescriptions_export.csv!")

# #     def export_pdf(self):
# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             cursor.execute("""
# #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# #             """)
# #             c = canvas.Canvas("prescriptions_export.pdf", pagesize=letter)
# #             c.setFont("Helvetica", 12)
# #             c.drawString(50, 750, "Digital Prescription System - Report")
# #             c.drawString(50, 730, f"Generated on: {datetime.date.today()}")
# #             y = 700
# #             c.drawString(50, y, "ID | Patient | Medication | Dosage | Doctor | Date")
# #             y -= 20
# #             for row in cursor.fetchall():
# #                 c.drawString(50, y, f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]}")
# #                 y -= 20
# #                 if y < 50:
# #                     c.showPage()
# #                     c.setFont("Helvetica", 12)
# #                     y = 750
# #             c.save()
# #             conn.close()
# #             messagebox.showinfo("Success", "Exported to prescriptions_export.pdf!")

# #     def select_patient(self, event):
# #         selected = self.patient_tree.selection()
# #         if selected:
# #             values = self.patient_tree.item(selected)["values"]
# #             self.clear_patient()
# #             self.p_name.insert(0, values[1])
# #             self.p_age.insert(0, values[2])
# #             self.p_gender.set(values[3])
# #             self.p_phone.insert(0, values[4])
# #             self.p_address.insert(0, values[5])

# #     def select_prescription(self, event):
# #         selected = self.prescription_tree.selection()
# #         if selected:
# #             values = self.prescription_tree.item(selected)["values"]
# #             self.clear_prescription()
# #             self.patient_combo.set(values[1])
# #             self.medication.insert(0, values[2])
# #             self.dosage.insert(0, values[3])
# #             self.doctor.insert(0, values[4])

# #     def clear_patient(self):
# #         self.p_name.delete(0, tk.END)
# #         self.p_age.delete(0, tk.END)
# #         self.p_gender.set("")
# #         self.p_phone.delete(0, tk.END)
# #         self.p_address.delete(0, tk.END)

# #     def clear_prescription(self):
# #         self.patient_combo.set("")
# #         self.medication.delete(0, tk.END)
# #         self.dosage.delete(0, tk.END)
# #         self.doctor.delete(0, tk.END)

# # if __name__ == "__main__":
# #     root = ctk.CTk()
# #     app = PrescriptionSystem(root)
# #     root.mainloop()


# import tkinter as tk
# from tkinter import ttk, messagebox
# import customtkinter as ctk
# import pyodbc
# from PIL import Image, ImageTk
# import datetime
# import csv
# from reportlab.lib.pagesizes import letter
# from reportlab.pdfgen import canvas
# import re

# # Database connection
# def connect_db():
#     try:
#         return pyodbc.connect(
#             'DRIVER={ODBC Driver 17 for SQL Server};'
#             'SERVER=localhost;'  # Replace with your SQL Server name
#             'DATABASE=PrescriptionDB;'
#             'Trusted_Connection=yes;'
#         )
#     except Exception as e:
#         messagebox.showerror("Error", f"Database connection failed: {str(e)}")
#         return None

# # Main Application
# class PrescriptionSystem:
#     def __init__(self, root):
#         ctk.set_appearance_mode("light")
#         ctk.set_default_color_theme("blue")
#         self.root = root
#         self.root.title("Digital Prescription System")
#         self.root.geometry("1000x650")
#         self.root.configure(bg="#E0F7FA")

#         # Welcome Page
#         self.show_welcome()

#     def show_welcome(self):
#         self.frame = ctk.CTkFrame(self.root, fg_color=("#4FC3F7", "#0288D1"))
#         self.frame.pack(fill="both", expand=True)

#         try:
#             img = Image.open("medical_logo.png")
#             img = img.resize((200, 200), Image.LANCZOS)
#             self.photo = ImageTk.PhotoImage(img)
#             ctk.CTkLabel(self.frame, image=self.photo, text="").pack(pady=20)
#         except:
#             ctk.CTkLabel(self.frame, text="[Image Not Found]", text_color="red").pack(pady=20)

#         ctk.CTkLabel(self.frame, text="Digital Prescription System", font=("Roboto", 28, "bold"), text_color="white").pack(pady=10)
#         ctk.CTkButton(self.frame, text="Enter System", font=("Roboto", 16), fg_color="#0288D1", hover_color="#01579B", command=self.show_main).pack(pady=20)

#     def show_main(self):
#         self.frame.destroy()
#         self.frame = ctk.CTkFrame(self.root, fg_color="#E0F7FA")
#         self.frame.pack(fill="both", expand=True)

#         self.notebook = ctk.CTkTabview(self.frame, fg_color="#FFFFFF", segmented_button_selected_color="#0288D1")
#         self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

#         self.patient_tab = self.notebook.add("Patients")
#         self.prescription_tab = self.notebook.add("Prescriptions")
#         self.reports_tab = self.notebook.add("Reports")
#         self.setup_patient_tab()
#         self.setup_prescription_tab()
#         self.setup_reports_tab()

#     def setup_patient_tab(self):
#         form = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
#         form.pack(pady=10, padx=10, fill="x")

#         fields = [("Name:", "p_name"), ("Age:", "p_age"), ("Gender:", "p_gender", ["Male", "Female", "Other"]), ("Phone:", "p_phone"), ("Address:", "p_address")]
#         for i, (label, attr, *values) in enumerate(fields):
#             ctk.CTkLabel(form, text=label, font=("Roboto", 12)).grid(row=i, column=0, padx=5, pady=5, sticky="e")
#             if values:
#                 setattr(self, attr, ctk.CTkComboBox(form, values=values[0], font=("Roboto", 12), width=200))
#             else:
#                 setattr(self, attr, ctk.CTkEntry(form, font=("Roboto", 12), width=200))
#             getattr(self, attr).grid(row=i, column=1, padx=5, pady=5)

#         btn_frame = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
#         btn_frame.pack(pady=5)
#         buttons = [("Add Patient", "#4CAF50", "#388E3C", self.add_patient), ("Update Patient", "#FFB300", "#F57C00", self.update_patient),
#                    ("Delete Patient", "#F44336", "#D32F2F", self.delete_patient), ("Clear", "#757575", "#616161", self.clear_patient)]
#         for text, fg, hover, cmd in buttons:
#             ctk.CTkButton(btn_frame, text=text, font=("Roboto", 12), fg_color=fg, hover_color=hover, command=cmd).pack(side="left", padx=5)

#         self.patient_tree = ttk.Treeview(self.patient_tab, columns=("ID", "Name", "Age", "Gender", "Phone", "Address"), show="headings")
#         for col in self.patient_tree["columns"]:
#             self.patient_tree.heading(col, text=col)
#         self.patient_tree.pack(fill="both", expand=True, padx=10, pady=10)
#         self.patient_tree.bind("<<TreeviewSelect>>", self.select_patient)
#         self.load_patients()

#     def setup_prescription_tab(self):
#         form = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
#         form.pack(pady=10, padx=10, fill="x")

#         fields = [("Patient:", "patient_combo", None), ("Medication:", "medication"), ("Dosage:", "dosage"), ("Doctor:", "doctor")]
#         for i, (label, attr, *values) in enumerate(fields):
#             ctk.CTkLabel(form, text=label, font=("Roboto", 12)).grid(row=i, column=0, padx=5, pady=5, sticky="e")
#             if label == "Patient:":
#                 setattr(self, attr, ctk.CTkComboBox(form, font=("Roboto", 12), width=200))
#             else:
#                 setattr(self, attr, ctk.CTkEntry(form, font=("Roboto", 12), width=200))
#             getattr(self, attr).grid(row=i, column=1, padx=5, pady=5)
#         self.load_patient_combo()

#         btn_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
#         btn_frame.pack(pady=5)
#         buttons = [("Add Prescription", "#4CAF50", "#388E3C", self.add_prescription), ("Update Prescription", "#FFB300", "#F57C00", self.update_prescription),
#                    ("Delete Prescription", "#F44336", "#D32F2F", self.delete_prescription), ("Clear", "#757575", "#616161", self.clear_prescription),
#                    ("Export CSV", "#0288D1", "#01579B", self.export_csv), ("Export PDF", "#0288D1", "#01579B", self.export_pdf)]
#         for text, fg, hover, cmd in buttons:
#             ctk.CTkButton(btn_frame, text=text, font=("Roboto", 12), fg_color=fg, hover_color=hover, command=cmd).pack(side="left", padx=5)

#         search_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
#         search_frame.pack(pady=5)
#         ctk.CTkLabel(search_frame, text="Search by Name/ID/Doctor:", font=("Roboto", 12)).pack(side="left", padx=5)
#         self.search_entry = ctk.CTkEntry(search_frame, font=("Roboto", 12), width=150)
#         self.search_entry.pack(side="left", padx=5)
#         ctk.CTkButton(search_frame, text="Search", font=("Roboto", 12), fg_color="#1976D2", hover_color="#1565C0", command=self.search_prescription).pack(side="left", padx=5)

#         self.prescription_tree = ttk.Treeview(self.prescription_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
#         for col in self.prescription_tree["columns"]:
#             self.prescription_tree.heading(col, text=col)
#         self.prescription_tree.pack(fill="both", expand=True, padx=10, pady=10)
#         self.prescription_tree.bind("<<TreeviewSelect>>", self.select_prescription)
#         self.prescription_tree.bind("<Double-1>", self.show_prescription_details)
#         self.load_prescriptions()

#     def setup_reports_tab(self):
#         # Prescription Count Report
#         ctk.CTkLabel(self.reports_tab, text="Prescriptions per Patient", font=("Roboto", 14, "bold")).pack(pady=5)
#         self.count_tree = ttk.Treeview(self.reports_tab, columns=("ID", "Name", "PrescriptionCount"), show="headings")
#         self.count_tree.heading("ID", text="ID")
#         self.count_tree.heading("Name", text="Patient Name")
#         self.count_tree.heading("PrescriptionCount", text="Prescriptions")
#         self.count_tree.pack(fill="both", expand=True, padx=10, pady=5)

#         # Recent Prescriptions Report
#         ctk.CTkLabel(self.reports_tab, text="Recent Prescriptions (Last 30 Days)", font=("Roboto", 14, "bold")).pack(pady=5)
#         self.recent_tree = ttk.Treeview(self.reports_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
#         for col in self.recent_tree["columns"]:
#             self.recent_tree.heading(col, text=col)
#         self.recent_tree.pack(fill="both", expand=True, padx=10, pady=5)

#         self.load_reports()

#     def load_patients(self):
#         for item in self.patient_tree.get_children():
#             self.patient_tree.delete(item)
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("SELECT PatientID, PatientName, Age, Gender, Phone, Address FROM Patients")
#             for row in cursor.fetchall():
#                 self.patient_tree.insert("", "end", values=row)
#             conn.close()

#     def load_patient_combo(self):
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("SELECT PatientID, PatientName FROM Patients")
#             patients = [(row[0], row[1]) for row in cursor.fetchall()]
#             self.patient_combo.configure(values=[f"{pid} - {name}" for pid, name in patients])
#             conn.close()

#     def load_prescriptions(self):
#         for item in self.prescription_tree.get_children():
#             self.prescription_tree.delete(item)
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("""
#                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
#                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
#             """)
#             for row in cursor.fetchall():
#                 self.prescription_tree.insert("", "end", values=row)
#             conn.close()

#     def load_reports(self):
#         # Prescription Count
#         for item in self.count_tree.get_children():
#             self.count_tree.delete(item)
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("""
#                 SELECT pt.PatientID, pt.PatientName, COUNT(p.PrescriptionID) as PrescriptionCount
#                 FROM Patients pt
#                 LEFT JOIN Prescriptions p ON pt.PatientID = p.PatientID
#                 GROUP BY pt.PatientID, pt.PatientName
#             """)
#             for row in cursor.fetchall():
#                 self.count_tree.insert("", "end", values=row)
#             conn.close()

#         # Recent Prescriptions
#         for item in self.recent_tree.get_children():
#             self.recent_tree.delete(item)
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("""
#                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
#                 FROM Prescriptions p
#                 JOIN Patients pt ON p.PatientID = pt.PatientID
#                 WHERE p.PrescriptionDate >= DATEADD(day, -30, GETDATE())
#             """)
#             for row in cursor.fetchall():
#                 self.recent_tree.insert("", "end", values=row)
#             conn.close()

#     def check_duplicate_phone(self, phone, patient_id=None):
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             if patient_id:
#                 cursor.execute("SELECT COUNT(*) FROM Patients WHERE Phone = ? AND PatientID != ?", (phone, patient_id))
#             else:
#                 cursor.execute("SELECT COUNT(*) FROM Patients WHERE Phone = ?", (phone,))
#             count = cursor.fetchone()[0]
#             conn.close()
#             return count > 0
#         return False

#     def add_patient(self):
#         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
#         if not all([name, age, gender, phone, address]):
#             messagebox.showwarning("Error", "Fill all fields!")
#             return
#         if not re.match(r'^\d{10,15}$', phone):
#             messagebox.showerror("Error", "Phone must be 10-15 digits!")
#             return
#         if self.check_duplicate_phone(phone):
#             messagebox.showerror("Error", "Phone number already exists!")
#             return
#         try:
#             age = int(age)
#             if age <= 0 or age > 120:
#                 raise ValueError
#         except:
#             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
#             return

#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("INSERT INTO Patients (PatientName, Age, Gender, Phone, Address) VALUES (?, ?, ?, ?, ?)", (name, age, gender, phone, address))
#             conn.commit()
#             conn.close()
#             self.load_patients()
#             self.load_patient_combo()
#             self.load_reports()
#             self.clear_patient()
#             messagebox.showinfo("Success", "Patient added!")

#     def update_patient(self):
#         selected = self.patient_tree.selection()
#         if not selected:
#             messagebox.showwarning("Error", "Select a patient!")
#             return
#         patient_id = self.patient_tree.item(selected)["values"][0]
#         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
#         if not all([name, age, gender, phone, address]):
#             messagebox.showwarning("Error", "Fill all fields!")
#             return
#         if not re.match(r'^\d{10,15}$', phone):
#             messagebox.showerror("Error", "Phone must be 10-15 digits!")
#             return
#         if self.check_duplicate_phone(phone, patient_id):
#             messagebox.showerror("Error", "Phone number already exists!")
#             return
#         try:
#             age = int(age)
#             if age <= 0 or age > 120:
#                 raise ValueError
#         except:
#             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
#             return

#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("UPDATE Patients SET PatientName = ?, Age = ?, Gender = ?, Phone = ?, Address = ? WHERE PatientID = ?",
#                            (name, age, gender, phone, address, patient_id))
#             conn.commit()
#             conn.close()
#             self.load_patients()
#             self.load_patient_combo()
#             self.load_reports()
#             self.clear_patient()
#             messagebox.showinfo("Success", "Patient updated!")

#     def delete_patient(self):
#         selected = self.patient_tree.selection()
#         if not selected:
#             messagebox.showwarning("Error", "Select a patient!")
#             return
#         patient_id = self.patient_tree.item(selected)["values"][0]
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("DELETE FROM Prescriptions WHERE PatientID = ?", (patient_id,))
#             cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
#             conn.commit()
#             conn.close()
#             self.load_patients()
#             self.load_patient_combo()
#             self.load_reports()
#             self.clear_patient()
#             messagebox.showinfo("Success", "Patient deleted!")

#     def add_prescription(self):
#         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
#         if not all([patient, medication, dosage, doctor]):
#             messagebox.showwarning("Error", "Fill all fields!")
#             return
#         patient_id = patient.split(" - ")[0]
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("INSERT INTO Prescriptions (PatientID, Medication, Dosage, Doctor, PrescriptionDate) VALUES (?, ?, ?, ?, ?)",
#                            (patient_id, medication, dosage, doctor, datetime.date.today()))
#             conn.commit()
#             conn.close()
#             self.load_prescriptions()
#             self.load_reports()
#             self.clear_prescription()
#             messagebox.showinfo("Success", "Prescription added!")

#     def update_prescription(self):
#         selected = self.prescription_tree.selection()
#         if not selected:
#             messagebox.showwarning("Error", "Select a prescription!")
#             return
#         prescription_id = self.prescription_tree.item(selected)["values"][0]
#         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
#         if not all([patient, medication, dosage, doctor]):
#             messagebox.showwarning("Error", "Fill all fields!")
#             return
#         patient_id = patient.split(" - ")[0]
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("UPDATE Prescriptions SET PatientID = ?, Medication = ?, Dosage = ?, Doctor = ? WHERE PrescriptionID = ?",
#                            (patient_id, medication, dosage, doctor, prescription_id))
#             conn.commit()
#             conn.close()
#             self.load_prescriptions()
#             self.load_reports()
#             self.clear_prescription()
#             messagebox.showinfo("Success", "Prescription updated!")

#     def delete_prescription(self):
#         selected = self.prescription_tree.selection()
#         if not selected:
#             messagebox.showwarning("Error", "Select a prescription!")
#             return
#         prescription_id = self.prescription_tree.item(selected)["values"][0]
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("DELETE FROM Prescriptions WHERE PrescriptionID = ?", (prescription_id,))
#             conn.commit()
#             conn.close()
#             self.load_prescriptions()
#             self.load_reports()
#             self.clear_prescription()
#             messagebox.showinfo("Success", "Prescription deleted!")

#     def search_prescription(self):
#         search_term = self.search_entry.get()
#         for item in self.prescription_tree.get_children():
#             self.prescription_tree.delete(item)
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("""
#                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
#                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
#                 WHERE pt.PatientName LIKE ? OR p.PrescriptionID = ? OR p.Doctor LIKE ?
#             """, (f"%{search_term}%", search_term, f"%{search_term}%"))
#             for row in cursor.fetchall():
#                 self.prescription_tree.insert("", "end", values=row)
#             conn.close()

#     def show_prescription_details(self, event):
#         selected = self.prescription_tree.selection()
#         if not selected:
#             return
#         prescription_id = self.prescription_tree.item(selected)["values"][0]
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("""
#                 SELECT p.PrescriptionID, pt.PatientName, pt.Age, pt.Gender, pt.Phone, pt.Address, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
#                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
#                 WHERE p.PrescriptionID = ?
#             """, (prescription_id,))
#             row = cursor.fetchone()
#             if row:
#                 details = f"Prescription ID: {row[0]}\nPatient: {row[1]}\nAge: {row[2]}\nGender: {row[3]}\nPhone: {row[4]}\nAddress: {row[5]}\nMedication: {row[6]}\nDosage: {row[7]}\nDoctor: {row[8]}\nDate: {row[9]}"
#                 messagebox.showinfo("Prescription Details", details)
#             conn.close()

#     def export_csv(self):
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("""
#                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
#                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
#             """)
#             with open("prescriptions_export.csv", "w", newline="") as f:
#                 writer = csv.writer(f)
#                 writer.writerow(["ID", "Patient", "Medication", "Dosage", "Doctor", "Date"])
#                 writer.writerows(cursor.fetchall())
#             conn.close()
#             messagebox.showinfo("Success", "Exported to prescriptions_export.csv!")

#     def export_pdf(self):
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             cursor.execute("""
#                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
#                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
#             """)
#             c = canvas.Canvas("prescriptions_export.pdf", pagesize=letter)
#             c.setFont("Helvetica", 12)
#             c.drawString(50, 750, "Digital Prescription System - Report")
#             c.drawString(50, 730, f"Generated on: {datetime.date.today()}")
#             y = 700
#             c.drawString(50, y, "ID | Patient | Medication | Dosage | Doctor | Date")
#             y -= 20
#             for row in cursor.fetchall():
#                 c.drawString(50, y, f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]}")
#                 y -= 20
#                 if y < 50:
#                     c.showPage()
#                     c.setFont("Helvetica", 12)
#                     y = 750
#             c.save()
#             conn.close()
#             messagebox.showinfo("Success", "Exported to prescriptions_export.pdf!")

#     def select_patient(self, event):
#         selected = self.patient_tree.selection()
#         if selected:
#             values = self.patient_tree.item(selected)["values"]
#             self.clear_patient()
#             self.p_name.insert(0, values[1])
#             self.p_age.insert(0, values[2])
#             self.p_gender.set(values[3])
#             self.p_phone.insert(0, values[4])
#             self.p_address.insert(0, values[5])

#     def select_prescription(self, event):
#         selected = self.prescription_tree.selection()
#         if selected:
#             values = self.prescription_tree.item(selected)["values"]
#             self.clear_prescription()
#             self.patient_combo.set(values[1])
#             self.medication.insert(0, values[2])
#             self.dosage.insert(0, values[3])
#             self.doctor.insert(0, values[4])

#     def clear_patient(self):
#         self.p_name.delete(0, tk.END)
#         self.p_age.delete(0, tk.END)
#         self.p_gender.set("")
#         self.p_phone.delete(0, tk.END)
#         self.p_address.delete(0, tk.END)

#     def clear_prescription(self):
#         self.patient_combo.set("")
#         self.medication.delete(0, tk.END)
#         self.dosage.delete(0, tk.END)
#         self.doctor.delete(0, tk.END)

# if __name__ == "__main__":
#     root = ctk.CTk()
#     app = PrescriptionSystem(root)
#     root.mainloop()


# # # # # import tkinter as tk
# # # # # from tkinter import ttk, messagebox
# # # # # import customtkinter as ctk
# # # # # import pyodbc
# # # # # from PIL import Image, ImageTk
# # # # # import datetime
# # # # # import csv
# # # # # from reportlab.lib.pagesizes import letter
# # # # # from reportlab.pdfgen import canvas
# # # # # import re

# # # # # # Database connection
# # # # # def connect_db():
# # # # #     try:
# # # # #         return pyodbc.connect(
# # # # #             'DRIVER={ODBC Driver 17 for SQL Server};'
# # # # #             'SERVER=localhost;'  # Replace with your SQL Server name
# # # # #             'DATABASE=PrescriptionDB;'
# # # # #             'Trusted_Connection=yes;'
# # # # #         )
# # # # #     except Exception as e:
# # # # #         messagebox.showerror("Error", f"Database connection failed: {str(e)}")
# # # # #         return None

# # # # # # Main Application
# # # # # class PrescriptionSystem:
# # # # #     def __init__(self, root):
# # # # #         ctk.set_appearance_mode("light")
# # # # #         ctk.set_default_color_theme("blue")
# # # # #         self.root = root
# # # # #         self.root.title("Digital Prescription System")
# # # # #         self.root.geometry("1000x650")
# # # # #         self.root.configure(bg="#E0F7FA")

# # # # #         # Welcome Page with Login
# # # # #         self.show_welcome()

# # # # #     def show_welcome(self):
# # # # #         self.frame = ctk.CTkFrame(self.root, fg_color=("#4FC3F7", "#0288D1"))
# # # # #         self.frame.pack(fill="both", expand=True)

# # # # #         try:
# # # # #             img = Image.open("medical_logo.png")
# # # # #             img = img.resize((200, 200), Image.LANCZOS)
# # # # #             self.photo = ImageTk.PhotoImage(img)
# # # # #             ctk.CTkLabel(self.frame, image=self.photo, text="").pack(pady=20)
# # # # #         except:
# # # # #             ctk.CTkLabel(self.frame, text="[Image Not Found]", text_color="red").pack(pady=20)

# # # # #         ctk.CTkLabel(self.frame, text="Digital Prescription System", font=("Roboto", 28, "bold"), text_color="white").pack(pady=10)

# # # # #         # Login Form
# # # # #         login_frame = ctk.CTkFrame(self.frame, fg_color="white", corner_radius=10)
# # # # #         login_frame.pack(pady=20, padx=20)

# # # # #         ctk.CTkLabel(login_frame, text="Username:", font=("Roboto", 14), text_color="black").grid(row=0, column=0, padx=10, pady=10, sticky="e")
# # # # #         self.username_entry = ctk.CTkEntry(login_frame, font=("Roboto", 14), width=200, placeholder_text="Enter username")
# # # # #         self.username_entry.grid(row=0, column=1, padx=10, pady=10)

# # # # #         ctk.CTkLabel(login_frame, text="Password:", font=("Roboto", 14), text_color="black").grid(row=1, column=0, padx=10, pady=10, sticky="e")
# # # # #         self.password_entry = ctk.CTkEntry(login_frame, font=("Roboto", 14), width=200, show="*", placeholder_text="Enter password")
# # # # #         self.password_entry.grid(row=1, column=1, padx=10, pady=10)

# # # # #         ctk.CTkButton(login_frame, text="Login", font=("Roboto", 14), fg_color="#0288D1", hover_color="#01579B", command=self.validate_login).grid(row=2, column=0, columnspan=2, pady=20)

# # # # #     def validate_login(self):
# # # # #         username = self.username_entry.get()
# # # # #         password = self.password_entry.get()

# # # # #         if not username or not password:
# # # # #             messagebox.showwarning("Error", "Please enter both username and password!")
# # # # #             return

# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             try:
# # # # #                 cursor = conn.cursor()
# # # # #                 cursor.execute("SELECT COUNT(*) FROM Users WHERE Username = ? AND Password = ?", (username, password))
# # # # #                 count = cursor.fetchone()[0]
# # # # #                 if count == 1:
# # # # #                     self.show_main()
# # # # #                 else:
# # # # #                     messagebox.showerror("Error", "Invalid username or password!")
# # # # #             except Exception as e:
# # # # #                 messagebox.showerror("Error", f"Login failed: {str(e)}")
# # # # #             finally:
# # # # #                 conn.close()
# # # # #         else:
# # # # #             messagebox.showerror("Error", "Database connection failed!")

# # # # #     def show_main(self):
# # # # #         self.frame.destroy()
# # # # #         self.frame = ctk.CTkFrame(self.root, fg_color="#E0F7FA")
# # # # #         self.frame.pack(fill="both", expand=True)

# # # # #         self.notebook = ctk.CTkTabview(self.frame, fg_color="#FFFFFF", segmented_button_selected_color="#0288D1")
# # # # #         self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

# # # # #         self.patient_tab = self.notebook.add("Patients")
# # # # #         self.prescription_tab = self.notebook.add("Prescriptions")
# # # # #         self.reports_tab = self.notebook.add("Reports")
# # # # #         self.setup_patient_tab()
# # # # #         self.setup_prescription_tab()
# # # # #         self.setup_reports_tab()

# # # # #     def setup_patient_tab(self):
# # # # #         form = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
# # # # #         form.pack(pady=10, padx=10, fill="x")

# # # # #         fields = [("Name:", "p_name"), ("Age:", "p_age"), ("Gender:", "p_gender", ["Male", "Female", "Other"]), ("Phone:", "p_phone"), ("Address:", "p_address")]
# # # # #         for i, (label, attr, *values) in enumerate(fields):
# # # # #             ctk.CTkLabel(form, text=label, font=("Roboto", 12)).grid(row=i, column=0, padx=5, pady=5, sticky="e")
# # # # #             if values:
# # # # #                 setattr(self, attr, ctk.CTkComboBox(form, values=values[0], font=("Roboto", 12), width=200))
# # # # #             else:
# # # # #                 setattr(self, attr, ctk.CTkEntry(form, font=("Roboto", 12), width=200))
# # # # #             getattr(self, attr).grid(row=i, column=1, padx=5, pady=5)

# # # # #         btn_frame = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
# # # # #         btn_frame.pack(pady=5)
# # # # #         buttons = [("Add Patient", "#4CAF50", "#388E3C", self.add_patient), ("Update Patient", "#FFB300", "#F57C00", self.update_patient),
# # # # #                    ("Delete Patient", "#F44336", "#D32F2F", self.delete_patient), ("Clear", "#757575", "#616161", self.clear_patient)]
# # # # #         for text, fg, hover, cmd in buttons:
# # # # #             ctk.CTkButton(btn_frame, text=text, font=("Roboto", 12), fg_color=fg, hover_color=hover, command=cmd).pack(side="left", padx=5)

# # # # #         self.patient_tree = ttk.Treeview(self.patient_tab, columns=("ID", "Name", "Age", "Gender", "Phone", "Address"), show="headings")
# # # # #         for col in self.patient_tree["columns"]:
# # # # #             self.patient_tree.heading(col, text=col)
# # # # #         self.patient_tree.pack(fill="both", expand=True, padx=10, pady=10)
# # # # #         self.patient_tree.bind("<<TreeviewSelect>>", self.select_patient)
# # # # #         self.load_patients()

# # # # #     def setup_prescription_tab(self):
# # # # #         form = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# # # # #         form.pack(pady=10, padx=10, fill="x")

# # # # #         fields = [("Patient:", "patient_combo", None), ("Medication:", "medication"), ("Dosage:", "dosage"), ("Doctor:", "doctor")]
# # # # #         for i, (label, attr, *values) in enumerate(fields):
# # # # #             ctk.CTkLabel(form, text=label, font=("Roboto", 12)).grid(row=i, column=0, padx=5, pady=5, sticky="e")
# # # # #             if label == "Patient:":
# # # # #                 setattr(self, attr, ctk.CTkComboBox(form, font=("Roboto", 12), width=200))
# # # # #             else:
# # # # #                 setattr(self, attr, ctk.CTkEntry(form, font=("Roboto", 12), width=200))
# # # # #             getattr(self, attr).grid(row=i, column=1, padx=5, pady=5)
# # # # #         self.load_patient_combo()

# # # # #         btn_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# # # # #         btn_frame.pack(pady=5)
# # # # #         buttons = [("Add Prescription", "#4CAF50", "#388E3C", self.add_prescription), ("Update Prescription", "#FFB300", "#F57C00", self.update_prescription),
# # # # #                    ("Delete Prescription", "#F44336", "#D32F2F", self.delete_prescription), ("Clear", "#757575", "#616161", self.clear_prescription),
# # # # #                    ("Export CSV", "#0288D1", "#01579B", self.export_csv), ("Export PDF", "#0288D1", "#01579B", self.export_pdf)]
# # # # #         for text, fg, hover, cmd in buttons:
# # # # #             ctk.CTkButton(btn_frame, text=text, font=("Roboto", 12), fg_color=fg, hover_color=hover, command=cmd).pack(side="left", padx=5)

# # # # #         search_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# # # # #         search_frame.pack(pady=5)
# # # # #         ctk.CTkLabel(search_frame, text="Search by Name/ID/Doctor:", font=("Roboto", 12)).pack(side="left", padx=5)
# # # # #         self.search_entry = ctk.CTkEntry(search_frame, font=("Roboto", 12), width=150)
# # # # #         self.search_entry.pack(side="left", padx=5)
# # # # #         ctk.CTkButton(search_frame, text="Search", font=("Roboto", 12), fg_color="#1976D2", hover_color="#1565C0", command=self.search_prescription).pack(side="left", padx=5)

# # # # #         self.prescription_tree = ttk.Treeview(self.prescription_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
# # # # #         for col in self.prescription_tree["columns"]:
# # # # #             self.prescription_tree.heading(col, text=col)
# # # # #         self.prescription_tree.pack(fill="both", expand=True, padx=10, pady=10)
# # # # #         self.prescription_tree.bind("<<TreeviewSelect>>", self.select_prescription)
# # # # #         self.prescription_tree.bind("<Double-1>", self.show_prescription_details)
# # # # #         self.load_prescriptions()

# # # # #     def setup_reports_tab(self):
# # # # #         ctk.CTkLabel(self.reports_tab, text="Prescriptions per Patient", font=("Roboto", 14, "bold")).pack(pady=5)
# # # # #         self.count_tree = ttk.Treeview(self.reports_tab, columns=("ID", "Name", "PrescriptionCount"), show="headings")
# # # # #         self.count_tree.heading("ID", text="ID")
# # # # #         self.count_tree.heading("Name", text="Patient Name")
# # # # #         self.count_tree.heading("PrescriptionCount", text="Prescriptions")
# # # # #         self.count_tree.pack(fill="both", expand=True, padx=10, pady=5)

# # # # #         ctk.CTkLabel(self.reports_tab, text="Recent Prescriptions (Last 30 Days)", font=("Roboto", 14, "bold")).pack(pady=5)
# # # # #         self.recent_tree = ttk.Treeview(self.reports_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
# # # # #         for col in self.recent_tree["columns"]:
# # # # #             self.recent_tree.heading(col, text=col)
# # # # #         self.recent_tree.pack(fill="both", expand=True, padx=10, pady=5)

# # # # #         self.load_reports()

# # # # #     def load_patients(self):
# # # # #         for item in self.patient_tree.get_children():
# # # # #             self.patient_tree.delete(item)
# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("SELECT PatientID, PatientName, Age, Gender, Phone, Address FROM Patients")
# # # # #             for row in cursor.fetchall():
# # # # #                 self.patient_tree.insert("", "end", values=row)
# # # # #             conn.close()

# # # # #     def load_patient_combo(self):
# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("SELECT PatientID, PatientName FROM Patients")
# # # # #             patients = [(row[0], row[1]) for row in cursor.fetchall()]
# # # # #             self.patient_combo.configure(values=[f"{pid} - {name}" for pid, name in patients])
# # # # #             conn.close()

# # # # #     def load_prescriptions(self):
# # # # #         for item in self.prescription_tree.get_children():
# # # # #             self.prescription_tree.delete(item)
# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("""
# # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # #             """)
# # # # #             for row in cursor.fetchall():
# # # # #                 self.prescription_tree.insert("", "end", values=row)
# # # # #             conn.close()

# # # # #     def load_reports(self):
# # # # #         for item in self.count_tree.get_children():
# # # # #             self.count_tree.delete(item)
# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("""
# # # # #                 SELECT pt.PatientID, pt.PatientName, COUNT(p.PrescriptionID) as PrescriptionCount
# # # # #                 FROM Patients pt
# # # # #                 LEFT JOIN Prescriptions p ON pt.PatientID = p.PatientID
# # # # #                 GROUP BY pt.PatientID, pt.PatientName
# # # # #             """)
# # # # #             for row in cursor.fetchall():
# # # # #                 self.count_tree.insert("", "end", values=row)
# # # # #             conn.close()

# # # # #         for item in self.recent_tree.get_children():
# # # # #             self.recent_tree.delete(item)
# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("""
# # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # #                 FROM Prescriptions p
# # # # #                 JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # #                 WHERE p.PrescriptionDate >= DATEADD(day, -30, GETDATE())
# # # # #             """)
# # # # #             for row in cursor.fetchall():
# # # # #                 self.recent_tree.insert("", "end", values=row)
# # # # #             conn.close()

# # # # #     def check_duplicate_phone(self, phone, patient_id=None):
# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             if patient_id:
# # # # #                 cursor.execute("SELECT COUNT(*) FROM Patients WHERE Phone = ? AND PatientID != ?", (phone, patient_id))
# # # # #             else:
# # # # #                 cursor.execute("SELECT COUNT(*) FROM Patients WHERE Phone = ?", (phone,))
# # # # #             count = cursor.fetchone()[0]
# # # # #             conn.close()
# # # # #             return count > 0
# # # # #         return False

# # # # #     def add_patient(self):
# # # # #         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
# # # # #         if not all([name, age, gender, phone, address]):
# # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # #             return
# # # # #         if not re.match(r'^\d{10,15}$', phone):
# # # # #             messagebox.showerror("Error", "Phone must be 10-15 digits!")
# # # # #             return
# # # # #         if self.check_duplicate_phone(phone):
# # # # #             messagebox.showerror("Error", "Phone number already exists!")
# # # # #             return
# # # # #         try:
# # # # #             age = int(age)
# # # # #             if age <= 0 or age > 120:
# # # # #                 raise ValueError
# # # # #         except:
# # # # #             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
# # # # #             return

# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("INSERT INTO Patients (PatientName, Age, Gender, Phone, Address) VALUES (?, ?, ?, ?, ?)", (name, age, gender, phone, address))
# # # # #             conn.commit()
# # # # #             conn.close()
# # # # #             self.load_patients()
# # # # #             self.load_patient_combo()
# # # # #             self.load_reports()
# # # # #             self.clear_patient()
# # # # #             messagebox.showinfo("Success", "Patient added!")

# # # # #     def update_patient(self):
# # # # #         selected = self.patient_tree.selection()
# # # # #         if not selected:
# # # # #             messagebox.showwarning("Error", "Select a patient to update!")
# # # # #             return
# # # # #         patient_id = self.patient_tree.item(selected)["values"][0]
# # # # #         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
# # # # #         if not all([name, age, gender, phone, address]):
# # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # #             return
# # # # #         if not re.match(r'^\d{10,15}$', phone):
# # # # #             messagebox.showerror("Error", "Phone must be 10-15 digits!")
# # # # #             return
# # # # #         if self.check_duplicate_phone(phone, patient_id):
# # # # #             messagebox.showerror("Error", "Phone number already exists!")
# # # # #             return
# # # # #         try:
# # # # #             age = int(age)
# # # # #             if age <= 0 or age > 120:
# # # # #                 raise ValueError
# # # # #         except:
# # # # #             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
# # # # #             return

# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("UPDATE Patients SET PatientName = ?, Age = ?, Gender = ?, Phone = ?, Address = ? WHERE PatientID = ?",
# # # # #                            (name, age, gender, phone, address, patient_id))
# # # # #             conn.commit()
# # # # #             conn.close()
# # # # #             self.load_patients()
# # # # #             self.load_patient_combo()
# # # # #             self.load_reports()
# # # # #             self.clear_patient()
# # # # #             messagebox.showinfo("Success", "Patient updated!")

# # # # #     def delete_patient(self):
# # # # #         selected = self.patient_tree.selection()
# # # # #         if not selected:
# # # # #             messagebox.showwarning("Error", "Please select a patient to delete!")
# # # # #             return
# # # # #         patient_id = self.patient_tree.item(selected)["values"][0]
# # # # #         patient_name = self.patient_tree.item(selected)["values"][1]
# # # # #         if not messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete patient '{patient_name}' and all their prescriptions?"):
# # # # #             return

# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             try:
# # # # #                 cursor = conn.cursor()
# # # # #                 cursor.execute("DELETE FROM Prescriptions WHERE PatientID = ?", (patient_id,))
# # # # #                 cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
# # # # #                 conn.commit()
# # # # #                 messagebox.showinfo("Success", f"Patient '{patient_name}' deleted!")
# # # # #             except Exception as e:
# # # # #                 messagebox.showerror("Error", f"Failed to delete patient: {str(e)}")
# # # # #             finally:
# # # # #                 conn.close()
# # # # #             self.load_patients()
# # # # #             self.load_patient_combo()
# # # # #             self.load_reports()
# # # # #             self.clear_patient()
# # # # #         else:
# # # # #             messagebox.showerror("Error", "Database connection failed!")

# # # # #     def add_prescription(self):
# # # # #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# # # # #         if not all([patient, medication, dosage, doctor]):
# # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # #             return
# # # # #         patient_id = patient.split(" - ")[0]
# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("INSERT INTO Prescriptions (PatientID, Medication, Dosage, Doctor, PrescriptionDate) VALUES (?, ?, ?, ?, ?)",
# # # # #                            (patient_id, medication, dosage, doctor, datetime.date.today()))
# # # # #             conn.commit()
# # # # #             conn.close()
# # # # #             self.load_prescriptions()
# # # # #             self.load_reports()
# # # # #             self.clear_prescription()
# # # # #             messagebox.showinfo("Success", "Prescription added!")

# # # # #     def update_prescription(self):
# # # # #         selected = self.prescription_tree.selection()
# # # # #         if not selected:
# # # # #             messagebox.showwarning("Error", "Select a prescription to update!")
# # # # #             return
# # # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # # #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# # # # #         if not all([patient, medication, dosage, doctor]):
# # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # #             return
# # # # #         patient_id = patient.split(" - ")[0]
# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("UPDATE Prescriptions SET PatientID = ?, Medication = ?, Dosage = ?, Doctor = ? WHERE PrescriptionID = ?",
# # # # #                            (patient_id, medication, dosage, doctor, prescription_id))
# # # # #             conn.commit()
# # # # #             conn.close()
# # # # #             self.load_prescriptions()
# # # # #             self.load_reports()
# # # # #             self.clear_prescription()
# # # # #             messagebox.showinfo("Success", "Prescription updated!")

# # # # #     def delete_prescription(self):
# # # # #         selected = self.prescription_tree.selection()
# # # # #         if not selected:
# # # # #             messagebox.showwarning("Error", "Please select a prescription to delete!")
# # # # #             return
# # # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # # #         patient_name = self.prescription_tree.item(selected)["values"][1]
# # # # #         if not messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete prescription ID {prescription_id} for {patient_name}?"):
# # # # #             return

# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             try:
# # # # #                 cursor = conn.cursor()
# # # # #                 cursor.execute("DELETE FROM Prescriptions WHERE PrescriptionID = ?", (prescription_id,))
# # # # #                 conn.commit()
# # # # #                 messagebox.showinfo("Success", f"Prescription ID {prescription_id} deleted!")
# # # # #             except Exception as e:
# # # # #                 messagebox.showerror("Error", f"Failed to delete prescription: {str(e)}")
# # # # #             finally:
# # # # #                 conn.close()
# # # # #             self.load_prescriptions()
# # # # #             self.load_reports()
# # # # #             self.clear_prescription()
# # # # #         else:
# # # # #             messagebox.showerror("Error", "Database connection failed!")

# # # # #     def search_prescription(self):
# # # # #         search_term = self.search_entry.get()
# # # # #         for item in self.prescription_tree.get_children():
# # # # #             self.prescription_tree.delete(item)
# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("""
# # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # #                 WHERE pt.PatientName LIKE ? OR p.PrescriptionID = ? OR p.Doctor LIKE ?
# # # # #             """, (f"%{search_term}%", search_term, f"%{search_term}%"))
# # # # #             for row in cursor.fetchall():
# # # # #                 self.prescription_tree.insert("", "end", values=row)
# # # # #             conn.close()

# # # # #     def show_prescription_details(self, event):
# # # # #         selected = self.prescription_tree.selection()
# # # # #         if not selected:
# # # # #             return
# # # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("""
# # # # #                 SELECT p.PrescriptionID, pt.PatientName, pt.Age, pt.Gender, pt.Phone, pt.Address, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # #                 WHERE p.PrescriptionID = ?
# # # # #             """, (prescription_id,))
# # # # #             row = cursor.fetchone()
# # # # #             if row:
# # # # #                 details = f"Prescription ID: {row[0]}\nPatient: {row[1]}\nAge: {row[2]}\nGender: {row[3]}\nPhone: {row[4]}\nAddress: {row[5]}\nMedication: {row[6]}\nDosage: {row[7]}\nDoctor: {row[8]}\nDate: {row[9]}"
# # # # #                 messagebox.showinfo("Prescription Details", details)
# # # # #             conn.close()

# # # # #     def export_csv(self):
# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("""
# # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # #             """)
# # # # #             with open("prescriptions_export.csv", "w", newline="") as f:
# # # # #                 writer = csv.writer(f)
# # # # #                 writer.writerow(["ID", "Patient", "Medication", "Dosage", "Doctor", "Date"])
# # # # #                 writer.writerows(cursor.fetchall())
# # # # #             conn.close()
# # # # #             messagebox.showinfo("Success", "Exported to CSV!")

# # # # #     def export_pdf(self):
# # # # #         conn = connect_db()
# # # # #         if conn:
# # # # #             cursor = conn.cursor()
# # # # #             cursor.execute("""
# # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # #             """)
# # # # #             c = canvas.Canvas("prescriptions_export.pdf", pagesize=letter)
# # # # #             c.setFont("Helvetica", 12)
# # # # #             c.drawString(50, 750, "Digital Prescription System - Report")
# # # # #             c.drawString(50, 730, f"Generated on: {datetime.date.today()}")
# # # # #             y = 700
# # # # #             c.drawString(50, y, "ID | Patient | Medication | Dosage | Doctor | Date")
# # # # #             y -= 20
# # # # #             for row in cursor.fetchall():
# # # # #                 c.drawString(50, y, f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]}")
# # # # #                 y -= 20
# # # # #                 if y < 50:
# # # # #                     c.showPage()
# # # # #                     c.setFont("Helvetica", 12)
# # # # #                     y = 750
# # # # #             c.save()
# # # # #             conn.close()
# # # # #             messagebox.showinfo("Success", "Exported to PDF!")

# # # # #     def select_patient(self, event):
# # # # #         selected = self.patient_tree.selection()
# # # # #         if selected:
# # # # #             values = self.patient_tree.item(selected)["values"]
# # # # #             self.clear_patient()
# # # # #             self.p_name.insert(0, values[1])
# # # # #             self.p_age.insert(0, values[2])
# # # # #             self.p_gender.set(values[3])
# # # # #             self.p_phone.insert(0, values[4])
# # # # #             self.p_address.insert(0, values[5])

# # # # #     def clear_patient(self):
# # # # #         self.p_name.delete(0, tk.END)
# # # # #         self.p_age.delete(0, tk.END)
# # # # #         self.p_gender.set("")
# # # # #         self.p_phone.delete(0, tk.END)
# # # # #         self.p_address.delete(0, tk.END)

# # # # #     def select_prescription(self, event):
# # # # #         selected = self.prescription_tree.selection()
# # # # #         if selected:
# # # # #             values = self.prescription_tree.item(selected)["values"]
# # # # #             self.clear_prescription()
# # # # #             self.patient_combo.set(values[1])
# # # # #             self.medication.insert(0, values[2])
# # # # #             self.dosage.insert(0, values[3])
# # # # #             self.doctor.insert(0, values[4])

# # # # #     def clear_prescription(self):
# # # # #         self.patient_combo.set("")
# # # # #         self.medication.delete(0, tk.END)
# # # # #         self.dosage.delete(0, tk.END)
# # # # #         self.doctor.delete(0, tk.END)

# # # # # if __name__ == "__main__":
# # # # #     root = ctk.CTk()
# # # # #     app = PrescriptionSystem(root)
# # # # #     root.mainloop()




















# # # # # # import tkinter as tk
# # # # # # from tkinter import ttk, messagebox
# # # # # # import customtkinter as ctk
# # # # # # import pyodbc
# # # # # # from PIL import Image, ImageTk
# # # # # # import datetime
# # # # # # import csv
# # # # # # from reportlab.lib.pagesizes import letter
# # # # # # from reportlab.pdfgen import canvas
# # # # # # import re
# # # # # # import os

# # # # # # # Database connection
# # # # # # def connect_db():
# # # # # #     try:
# # # # # #         return pyodbc.connect(
# # # # # #             'DRIVER={ODBC Driver 17 for SQL Server};'
# # # # # #             'SERVER=localhost;'  # Replace with your SQL Server name
# # # # # #             'DATABASE=PrescriptionDB;'
# # # # # #             'Trusted_Connection=yes;'
# # # # # #         )
# # # # # #     except Exception as e:
# # # # # #         messagebox.showerror("Error", f"Database connection failed: {str(e)}")
# # # # # #         return None

# # # # # # # Main Application
# # # # # # class PrescriptionSystem:
# # # # # #     def __init__(self, root):
# # # # # #         ctk.set_appearance_mode("light")
# # # # # #         ctk.set_default_color_theme("blue")
# # # # # #         self.root = root
# # # # # #         self.root.title("Digital Prescription System")
# # # # # #         self.root.geometry("1000x650")
# # # # # #         self.root.configure(bg="#E0F7FA")

# # # # # #         # Welcome Page with Login
# # # # # #         self.show_welcome()

# # # # # #     def show_welcome(self):
# # # # # #         self.frame = ctk.CTkFrame(self.root, fg_color=("#4FC3F7", "#0288D1"))
# # # # # #         self.frame.pack(fill="both", expand=True)

# # # # # #         try:
# # # # # #             img = Image.open("medical_logo.png")
# # # # # #             img = img.resize((200, 200), Image.LANCZOS)
# # # # # #             self.photo = ImageTk.PhotoImage(img)
# # # # # #             ctk.CTkLabel(self.frame, image=self.photo, text="").pack(pady=20)
# # # # # #         except:
# # # # # #             ctk.CTkLabel(self.frame, text="[Image Not Found]", text_color="red").pack(pady=20)

# # # # # #         ctk.CTkLabel(self.frame, text="Digital Prescription System", font=("Roboto", 28, "bold"), text_color="white").pack(pady=10)

# # # # # #         # Login Form
# # # # # #         login_frame = ctk.CTkFrame(self.frame, fg_color="white", corner_radius=10)
# # # # # #         login_frame.pack(pady=20, padx=20)

# # # # # #         ctk.CTkLabel(login_frame, text="Username:", font=("Roboto", 14), text_color="black").grid(row=0, column=0, padx=10, pady=10, sticky="e")
# # # # # #         self.username_entry = ctk.CTkEntry(login_frame, font=("Roboto", 14), width=200, placeholder_text="Enter username")
# # # # # #         self.username_entry.grid(row=0, column=1, padx=10, pady=10)

# # # # # #         ctk.CTkLabel(login_frame, text="Password:", font=("Roboto", 14), text_color="black").grid(row=1, column=0, padx=10, pady=10, sticky="e")
# # # # # #         self.password_entry = ctk.CTkEntry(login_frame, font=("Roboto", 14), width=200, show="*", placeholder_text="Enter password")
# # # # # #         self.password_entry.grid(row=1, column=1, padx=10, pady=10)

# # # # # #         ctk.CTkButton(login_frame, text="Login", font=("Roboto", 14), fg_color="#0288D1", hover_color="#01579B", command=self.validate_login).grid(row=2, column=0, columnspan=2, pady=20)

# # # # # #     def validate_login(self):
# # # # # #         username = self.username_entry.get()
# # # # # #         password = self.password_entry.get()

# # # # # #         if not username or not password:
# # # # # #             messagebox.showwarning("Error", "Please enter both username and password!")
# # # # # #             return

# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             try:
# # # # # #                 cursor = conn.cursor()
# # # # # #                 cursor.execute("SELECT COUNT(*) FROM Users WHERE Username = ? AND Password = ?", (username, password))
# # # # # #                 count = cursor.fetchone()[0]
# # # # # #                 if count == 1:
# # # # # #                     self.show_main()
# # # # # #                 else:
# # # # # #                     messagebox.showerror("Error", "Invalid username or password!")
# # # # # #             except Exception as e:
# # # # # #                 messagebox.showerror("Error", f"Login failed: {str(e)}")
# # # # # #             finally:
# # # # # #                 conn.close()
# # # # # #         else:
# # # # # #             messagebox.showerror("Error", "Database connection failed!")

# # # # # #     def show_main(self):
# # # # # #         self.frame.destroy()
# # # # # #         self.frame = ctk.CTkFrame(self.root, fg_color="#E0F7FA")
# # # # # #         self.frame.pack(fill="both", expand=True)

# # # # # #         self.notebook = ctk.CTkTabview(self.frame, fg_color="#FFFFFF", segmented_button_selected_color="#0288D1")
# # # # # #         self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

# # # # # #         self.patient_tab = self.notebook.add("Patients")
# # # # # #         self.prescription_tab = self.notebook.add("Prescriptions")
# # # # # #         self.reports_tab = self.notebook.add("Reports")
# # # # # #         self.setup_patient_tab()
# # # # # #         self.setup_prescription_tab()
# # # # # #         self.setup_reports_tab()

# # # # # #     def setup_patient_tab(self):
# # # # # #         form = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
# # # # # #         form.pack(pady=10, padx=10, fill="x")

# # # # # #         fields = [("Name:", "p_name"), ("Age:", "p_age"), ("Gender:", "p_gender", ["Male", "Female", "Other"]), ("Phone:", "p_phone"), ("Address:", "p_address")]
# # # # # #         for i, (label, attr, *values) in enumerate(fields):
# # # # # #             ctk.CTkLabel(form, text=label, font=("Roboto", 12)).grid(row=i, column=0, padx=5, pady=5, sticky="e")
# # # # # #             if values:
# # # # # #                 setattr(self, attr, ctk.CTkComboBox(form, values=values[0], font=("Roboto", 12), width=200))
# # # # # #             else:
# # # # # #                 setattr(self, attr, ctk.CTkEntry(form, font=("Roboto", 12), width=200))
# # # # # #             getattr(self, attr).grid(row=i, column=1, padx=5, pady=5)

# # # # # #         btn_frame = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
# # # # # #         btn_frame.pack(pady=5)
# # # # # #         buttons = [("Add Patient", "#4CAF50", "#388E3C", self.add_patient), ("Update Patient", "#FFB300", "#F57C00", self.update_patient),
# # # # # #                    ("Delete Patient", "#F44336", "#D32F2F", self.delete_patient), ("Clear", "#757575", "#616161", self.clear_patient)]
# # # # # #         for text, fg, hover, cmd in buttons:
# # # # # #             ctk.CTkButton(btn_frame, text=text, font=("Roboto", 12), fg_color=fg, hover_color=hover, command=cmd).pack(side="left", padx=5)

# # # # # #         self.patient_tree = ttk.Treeview(self.patient_tab, columns=("ID", "Name", "Age", "Gender", "Phone", "Address"), show="headings")
# # # # # #         for col in self.patient_tree["columns"]:
# # # # # #             self.patient_tree.heading(col, text=col)
# # # # # #         self.patient_tree.pack(fill="both", expand=True, padx=10, pady=10)
# # # # # #         self.patient_tree.bind("<<TreeviewSelect>>", self.select_patient)
# # # # # #         self.load_patients()

# # # # # #     def setup_prescription_tab(self):
# # # # # #         form = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# # # # # #         form.pack(pady=10, padx=10, fill="x")

# # # # # #         fields = [("Patient:", "patient_combo", None), ("Medication:", "medication"), ("Dosage:", "dosage"), ("Doctor:", "doctor")]
# # # # # #         for i, (label, attr, *values) in enumerate(fields):
# # # # # #             ctk.CTkLabel(form, text=label, font=("Roboto", 12)).grid(row=i, column=0, padx=5, pady=5, sticky="e")
# # # # # #             if label == "Patient:":
# # # # # #                 setattr(self, attr, ctk.CTkComboBox(form, font=("Roboto", 12), width=200))
# # # # # #             else:
# # # # # #                 setattr(self, attr, ctk.CTkEntry(form, font=("Roboto", 12), width=200))
# # # # # #             getattr(self, attr).grid(row=i, column=1, padx=5, pady=5)
# # # # # #         self.load_patient_combo()

# # # # # #         btn_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# # # # # #         btn_frame.pack(pady=5)
# # # # # #         buttons = [("Add Prescription", "#4CAF50", "#388E3C", self.add_prescription), ("Update Prescription", "#FFB300", "#F57C00", self.update_prescription),
# # # # # #                    ("Delete Prescription", "#F44336", "#D32F2F", self.delete_prescription), ("Clear", "#757575", "#616161", self.clear_prescription),
# # # # # #                    ("Export CSV", "#0288D1", "#01579B", self.export_csv), ("Export PDF", "#0288D1", "#01579B", self.export_pdf)]
# # # # # #         for text, fg, hover, cmd in buttons:
# # # # # #             ctk.CTkButton(btn_frame, text=text, font=("Roboto", 12), fg_color=fg, hover_color=hover, command=cmd).pack(side="left", padx=5)

# # # # # #         search_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# # # # # #         search_frame.pack(pady=5)
# # # # # #         ctk.CTkLabel(search_frame, text="Search by Name/ID/Doctor:", font=("Roboto", 12)).pack(side="left", padx=5)
# # # # # #         self.search_entry = ctk.CTkEntry(search_frame, font=("Roboto", 12), width=150)
# # # # # #         self.search_entry.pack(side="left", padx=5)
# # # # # #         ctk.CTkButton(search_frame, text="Search", font=("Roboto", 12), fg_color="#1976D2", hover_color="#1565C0", command=self.search_prescription).pack(side="left", padx=5)

# # # # # #         self.prescription_tree = ttk.Treeview(self.prescription_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
# # # # # #         for col in self.prescription_tree["columns"]:
# # # # # #             self.prescription_tree.heading(col, text=col)
# # # # # #         self.prescription_tree.pack(fill="both", expand=True, padx=10, pady=10)
# # # # # #         self.prescription_tree.bind("<<TreeviewSelect>>", self.select_prescription)
# # # # # #         self.prescription_tree.bind("<Double-1>", self.show_prescription_details)
# # # # # #         self.load_prescriptions()

# # # # # #     def setup_reports_tab(self):
# # # # # #         ctk.CTkLabel(self.reports_tab, text="Prescriptions per Patient", font=("Roboto", 14, "bold")).pack(pady=5)
# # # # # #         self.count_tree = ttk.Treeview(self.reports_tab, columns=("ID", "Name", "PrescriptionCount"), show="headings")
# # # # # #         self.count_tree.heading("ID", text="ID")
# # # # # #         self.count_tree.heading("Name", text="Patient Name")
# # # # # #         self.count_tree.heading("PrescriptionCount", text="Prescriptions")
# # # # # #         self.count_tree.pack(fill="both", expand=True, padx=10, pady=5)

# # # # # #         ctk.CTkLabel(self.reports_tab, text="Recent Prescriptions (Last 30 Days)", font=("Roboto", 14, "bold")).pack(pady=5)
# # # # # #         self.recent_tree = ttk.Treeview(self.reports_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
# # # # # #         for col in self.recent_tree["columns"]:
# # # # # #             self.recent_tree.heading(col, text=col)
# # # # # #         self.recent_tree.pack(fill="both", expand=True, padx=10, pady=5)

# # # # # #         self.load_reports()

# # # # # #     def load_patients(self):
# # # # # #         for item in self.patient_tree.get_children():
# # # # # #             self.patient_tree.delete(item)
# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             cursor = conn.cursor()
# # # # # #             cursor.execute("SELECT PatientID, PatientName, Age, Gender, Phone, Address FROM Patients")
# # # # # #             for row in cursor.fetchall():
# # # # # #                 self.patient_tree.insert("", "end", values=row)
# # # # # #             conn.close()

# # # # # #     def load_patient_combo(self):
# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             cursor = conn.cursor()
# # # # # #             cursor.execute("SELECT PatientID, PatientName FROM Patients")
# # # # # #             patients = [(row[0], row[1]) for row in cursor.fetchall()]
# # # # # #             self.patient_combo.configure(values=[f"{pid} - {name}" for pid, name in patients])
# # # # # #             conn.close()

# # # # # #     def load_prescriptions(self):
# # # # # #         for item in self.prescription_tree.get_children():
# # # # # #             self.prescription_tree.delete(item)
# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             cursor = conn.cursor()
# # # # # #             cursor.execute("""
# # # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # #             """)
# # # # # #             for row in cursor.fetchall():
# # # # # #                 self.prescription_tree.insert("", "end", values=row)
# # # # # #             conn.close()

# # # # # #     def load_reports(self):
# # # # # #         for item in self.count_tree.get_children():
# # # # # #             self.count_tree.delete(item)
# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             cursor = conn.cursor()
# # # # # #             cursor.execute("""
# # # # # #                 SELECT pt.PatientID, pt.PatientName, COUNT(p.PrescriptionID) as PrescriptionCount
# # # # # #                 FROM Patients pt
# # # # # #                 LEFT JOIN Prescriptions p ON pt.PatientID = p.PatientID
# # # # # #                 GROUP BY pt.PatientID, pt.PatientName
# # # # # #             """)
# # # # # #             for row in cursor.fetchall():
# # # # # #                 self.count_tree.insert("", "end", values=row)
# # # # # #             conn.close()

# # # # # #         for item in self.recent_tree.get_children():
# # # # # #             self.recent_tree.delete(item)
# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             cursor = conn.cursor()
# # # # # #             cursor.execute("""
# # # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # #                 FROM Prescriptions p
# # # # # #                 JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # #                 WHERE p.PrescriptionDate >= DATEADD(day, -30, GETDATE())
# # # # # #             """)
# # # # # #             for row in cursor.fetchall():
# # # # # #                 self.recent_tree.insert("", "end", values=row)
# # # # # #             conn.close()

# # # # # #     def check_duplicate_phone(self, phone, patient_id=None):
# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             cursor = conn.cursor()
# # # # # #             if patient_id:
# # # # # #                 cursor.execute("SELECT COUNT(*) FROM Patients WHERE Phone = ? AND PatientID != ?", (phone, patient_id))
# # # # # #             else:
# # # # # #                 cursor.execute("SELECT COUNT(*) FROM Patients WHERE Phone = ?", (phone,))
# # # # # #             count = cursor.fetchone()[0]
# # # # # #             conn.close()
# # # # # #             return count > 0
# # # # # #         return False

# # # # # #     def add_patient(self):
# # # # # #         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
# # # # # #         if not all([name, age, gender, phone, address]):
# # # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # # #             return
# # # # # #         if not re.match(r'^\d{10,15}$', phone):
# # # # # #             messagebox.showerror("Error", "Phone must be 10-15 digits!")
# # # # # #             return
# # # # # #         if self.check_duplicate_phone(phone):
# # # # # #             messagebox.showerror("Error", "Phone number already exists!")
# # # # # #             return
# # # # # #         try:
# # # # # #             age = int(age)
# # # # # #             if age <= 0 or age > 120:
# # # # # #                 raise ValueError
# # # # # #         except:
# # # # # #             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
# # # # # #             return

# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             cursor = conn.cursor()
# # # # # #             cursor.execute("INSERT INTO Patients (PatientName, Age, Gender, Phone, Address) VALUES (?, ?, ?, ?, ?)", (name, age, gender, phone, address))
# # # # # #             conn.commit()
# # # # # #             conn.close()
# # # # # #             self.load_patients()
# # # # # #             self.load_patient_combo()
# # # # # #             self.load_reports()
# # # # # #             self.clear_patient()
# # # # # #             messagebox.showinfo("Success", "Patient added!")

# # # # # #     def update_patient(self):
# # # # # #         selected = self.patient_tree.selection()
# # # # # #         if not selected:
# # # # # #             messagebox.showwarning("Error", "Select a patient to update!")
# # # # # #             return
# # # # # #         patient_id = self.patient_tree.item(selected)["values"][0]
# # # # # #         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
# # # # # #         if not all([name, age, gender, phone, address]):
# # # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # # #             return
# # # # # #         if not re.match(r'^\d{10,15}$', phone):
# # # # # #             messagebox.showerror("Error", "Phone must be 10-15 digits!")
# # # # # #             return
# # # # # #         if self.check_duplicate_phone(phone, patient_id):
# # # # # #             messagebox.showerror("Error", "Phone number already exists!")
# # # # # #             return
# # # # # #         try:
# # # # # #             age = int(age)
# # # # # #             if age <= 0 or age > 120:
# # # # # #                 raise ValueError
# # # # # #         except:
# # # # # #             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
# # # # # #             return

# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             cursor = conn.cursor()
# # # # # #             cursor.execute("UPDATE Patients SET PatientName = ?, Age = ?, Gender = ?, Phone = ?, Address = ? WHERE PatientID = ?",
# # # # # #                            (name, age, gender, phone, address, patient_id))
# # # # # #             conn.commit()
# # # # # #             conn.close()
# # # # # #             self.load_patients()
# # # # # #             self.load_patient_combo()
# # # # # #             self.load_reports()
# # # # # #             self.clear_patient()
# # # # # #             messagebox.showinfo("Success", "Patient updated!")

# # # # # #     def delete_patient(self):
# # # # # #         selected = self.patient_tree.selection()
# # # # # #         if not selected:
# # # # # #             messagebox.showwarning("Error", "Please select a patient to delete!")
# # # # # #             return
# # # # # #         patient_id = self.patient_tree.item(selected)["values"][0]
# # # # # #         patient_name = self.patient_tree.item(selected)["values"][1]
# # # # # #         if not messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete patient '{patient_name}' and all their prescriptions?"):
# # # # # #             return

# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             try:
# # # # # #                 cursor = conn.cursor()
# # # # # #                 cursor.execute("DELETE FROM Prescriptions WHERE PatientID = ?", (patient_id,))
# # # # # #                 cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
# # # # # #                 conn.commit()
# # # # # #                 messagebox.showinfo("Success", f"Patient '{patient_name}' deleted!")
# # # # # #             except Exception as e:
# # # # # #                 messagebox.showerror("Error", f"Failed to delete patient: {str(e)}")
# # # # # #             finally:
# # # # # #                 conn.close()
# # # # # #             self.load_patients()
# # # # # #             self.load_patient_combo()
# # # # # #             self.load_reports()
# # # # # #             self.clear_patient()
# # # # # #         else:
# # # # # #             messagebox.showerror("Error", "Database connection failed!")

# # # # # #     def add_prescription(self):
# # # # # #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# # # # # #         if not all([patient, medication, dosage, doctor]):
# # # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # # #             return
# # # # # #         patient_id = patient.split(" - ")[0]
# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             cursor = conn.cursor()
# # # # # #             cursor.execute("INSERT INTO Prescriptions (PatientID, Medication, Dosage, Doctor, PrescriptionDate) VALUES (?, ?, ?, ?, ?)",
# # # # # #                            (patient_id, medication, dosage, doctor, datetime.date.today()))
# # # # # #             conn.commit()
# # # # # #             conn.close()
# # # # # #             self.load_prescriptions()
# # # # # #             self.load_reports()
# # # # # #             self.clear_prescription()
# # # # # #             messagebox.showinfo("Success", "Prescription added!")

# # # # # #     def update_prescription(self):
# # # # # #         selected = self.prescription_tree.selection()
# # # # # #         if not selected:
# # # # # #             messagebox.showwarning("Error", "Select a prescription to update!")
# # # # # #             return
# # # # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # # # #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# # # # # #         if not all([patient, medication, dosage, doctor]):
# # # # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # # # #             return
# # # # # #         patient_id = patient.split(" - ")[0]
# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             cursor = conn.cursor()
# # # # # #             cursor.execute("UPDATE Prescriptions SET PatientID = ?, Medication = ?, Dosage = ?, Doctor = ? WHERE PrescriptionID = ?",
# # # # # #                            (patient_id, medication, dosage, doctor, prescription_id))
# # # # # #             conn.commit()
# # # # # #             conn.close()
# # # # # #             self.load_prescriptions()
# # # # # #             self.load_reports()
# # # # # #             self.clear_prescription()
# # # # # #             messagebox.showinfo("Success", "Prescription updated!")

# # # # # #     def delete_prescription(self):
# # # # # #         selected = self.prescription_tree.selection()
# # # # # #         if not selected:
# # # # # #             messagebox.showwarning("Error", "Please select a prescription to delete!")
# # # # # #             return
# # # # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # # # #         patient_name = self.prescription_tree.item(selected)["values"][1]
# # # # # #         if not messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete prescription ID {prescription_id} for {patient_name}?"):
# # # # # #             return

# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             try:
# # # # # #                 cursor = conn.cursor()
# # # # # #                 cursor.execute("DELETE FROM Prescriptions WHERE PrescriptionID = ?", (prescription_id,))
# # # # # #                 conn.commit()
# # # # # #                 messagebox.showinfo("Success", f"Prescription ID {prescription_id} deleted!")
# # # # # #             except Exception as e:
# # # # # #                 messagebox.showerror("Error", f"Failed to delete prescription: {str(e)}")
# # # # # #             finally:
# # # # # #                 conn.close()
# # # # # #             self.load_prescriptions()
# # # # # #             self.load_reports()
# # # # # #             self.clear_prescription()
# # # # # #         else:
# # # # # #             messagebox.showerror("Error", "Database connection failed!")

# # # # # #     def search_prescription(self):
# # # # # #         search_term = self.search_entry.get()
# # # # # #         for item in self.prescription_tree.get_children():
# # # # # #             self.prescription_tree.delete(item)
# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             cursor = conn.cursor()
# # # # # #             cursor.execute("""
# # # # # #                 SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # #                 WHERE pt.PatientName LIKE ? OR p.PrescriptionID = ? OR p.Doctor LIKE ?
# # # # # #             """, (f"%{search_term}%", search_term, f"%{search_term}%"))
# # # # # #             for row in cursor.fetchall():
# # # # # #                 self.prescription_tree.insert("", "end", values=row)
# # # # # #             conn.close()

# # # # # #     def show_prescription_details(self, event):
# # # # # #         selected = self.prescription_tree.selection()
# # # # # #         if not selected:
# # # # # #             return
# # # # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             cursor = conn.cursor()
# # # # # #             cursor.execute("""
# # # # # #                 SELECT p.PrescriptionID, pt.PatientName, pt.Age, pt.Gender, pt.Phone, pt.Address, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # #                 FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # #                 WHERE p.PrescriptionID = ?
# # # # # #             """, (prescription_id,))
# # # # # #             row = cursor.fetchone()
# # # # # #             if row:
# # # # # #                 details = f"Prescription ID: {row[0]}\nPatient: {row[1]}\nAge: {row[2]}\nGender: {row[3]}\nPhone: {row[4]}\nAddress: {row[5]}\nMedication: {row[6]}\nDosage: {row[7]}\nDoctor: {row[8]}\nDate: {row[9]}"
# # # # # #                 messagebox.showinfo("Prescription Details", details)
# # # # # #             conn.close()

# # # # # #     def export_csv(self):
# # # # # #         timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M")
# # # # # #         filename = f"prescriptions_export_{timestamp}.csv"
# # # # # #         if os.path.exists(filename):
# # # # # #             if not messagebox.askyesno("File Exists", f"{filename} already exists. Overwrite?"):
# # # # # #                 return

# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             try:
# # # # # #                 cursor = conn.cursor()
# # # # # #                 cursor.execute("""
# # # # # #                     SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # #                     FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # #                 """)
# # # # # #                 with open(filename, "w", newline="", encoding="utf-8") as f:
# # # # # #                     writer = csv.writer(f)
# # # # # #                     writer.writerow(["ID", "Patient", "Medication", "Dosage", "Doctor", "Date"])
# # # # # #                     writer.writerows(cursor.fetchall())
# # # # # #                 messagebox.showinfo("Success", f"Exported to {filename}!")
# # # # # #             except Exception as e:
# # # # # #                 messagebox.showerror("Error", f"Failed to export CSV: {str(e)}")
# # # # # #             finally:
# # # # # #                 conn.close()
# # # # # #         else:
# # # # # #             messagebox.showerror("Error", "Database connection failed!")

# # # # # #     def export_pdf(self):
# # # # # #         timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M")
# # # # # #         filename = f"prescriptions_export_{timestamp}.pdf"
# # # # # #         if os.path.exists(filename):
# # # # # #             if not messagebox.askyesno("File Exists", f"{filename} already exists. Overwrite?"):
# # # # # #                 return

# # # # # #         conn = connect_db()
# # # # # #         if conn:
# # # # # #             try:
# # # # # #                 cursor = conn.cursor()
# # # # # #                 cursor.execute("""
# # # # # #                     SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # # # #                     FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # # # #                 """)
# # # # # #                 c = canvas.Canvas(filename, pagesize=letter)
# # # # # #                 c.setFont("Helvetica-Bold", 14)
# # # # # #                 c.drawString(50, 750, "Digital Prescription System - Report")
# # # # # #                 c.setFont("Helvetica", 12)
# # # # # #                 c.drawString(50, 730, f"Generated on: {datetime.date.today()}")
# # # # # #                 c.drawString(50, 710, "-" * 100)
                
# # # # # #                 # Table headers
# # # # # #                 headers = ["ID", "Patient", "Medication", "Dosage", "Doctor", "Date"]
# # # # # #                 x_positions = [50, 80, 200, 300, 350, 450]
# # # # # #                 y = 690
# # # # # #                 c.setFont("Helvetica-Bold", 12)
# # # # # #                 for i, header in enumerate(headers):
# # # # # #                     c.drawString(x_positions[i], y, header)
# # # # # #                 c.setFont("Helvetica", 12)
# # # # # #                 y -= 20

# # # # # #                 # Data rows
# # # # # #                 for row in cursor.fetchall():
# # # # # #                     for i, value in enumerate(row):
# # # # # #                         c.drawString(x_positions[i], y, str(value))
# # # # # #                     y -= 20
# # # # # #                     if y < 50:
# # # # # #                         c.showPage()
# # # # # #                         c.setFont("Helvetica-Bold", 12)
# # # # # #                         y = 750
# # # # # #                         for i, header in enumerate(headers):
# # # # # #                             c.drawString(x_positions[i], y, header)
# # # # # #                         c.setFont("Helvetica", 12)
# # # # # #                         y -= 20
# # # # # #                 c.save()
# # # # # #                 messagebox.showinfo("Success", f"Exported to {filename}!")
# # # # # #             except Exception as e:
# # # # # #                 messagebox.showerror("Error", f"Failed to export PDF: {str(e)}")
# # # # # #             finally:
# # # # # #                 conn.close()
# # # # # #         else:
# # # # # #             messagebox.showerror("Error", "Database connection failed!")

# # # # # #     def select_patient(self, event):
# # # # # #         selected = self.patient_tree.selection()
# # # # # #         if selected:
# # # # # #             values = self.patient_tree.item(selected)["values"]
# # # # # #             self.clear_patient()
# # # # # #             self.p_name.insert(0, values[1])
# # # # # #             self.p_age.insert(0, values[2])
# # # # # #             self.p_gender.set(values[3])
# # # # # #             self.p_phone.insert(0, values[4])
# # # # # #             self.p_address.insert(0, values[5])

# # # # # #     def select_prescription(self, event):
# # # # # #         selected = self.prescription_tree.selection()
# # # # # #         if selected:
# # # # # #             values = self.prescription_tree.item(selected)["values"]
# # # # # #             self.clear_prescription()
# # # # # #             self.patient_combo.set(values[1])
# # # # # #             self.medication.insert(0, values[2])
# # # # # #             self.dosage.insert(0, values[3])
# # # # # #             self.doctor.insert(0, values[4])

# # # # # #     def clear_patient(self):
# # # # # #         self.p_name.delete(0, tk.END)
# # # # # #         self.p_age.delete(0, tk.END)
# # # # # #         self.p_gender.set("")
# # # # # #         self.p_phone.delete(0, tk.END)
# # # # # #         self.p_address.delete(0, tk.END)

# # # # # #     def clear_prescription(self):
# # # # # #         self.patient_combo.set("")
# # # # # #         self.medication.delete(0, tk.END)
# # # # # #         self.dosage.delete(0, tk.END)
# # # # # #         self.doctor.delete(0, tk.END)

# # # # # # if __name__ == "__main__":
# # # # # #     root = ctk.CTk()
# # # # # #     app = PrescriptionSystem(root)
# # # # # #     root.mainloop()

# # # # import tkinter as tk
# # # # from tkinter import ttk, messagebox
# # # # import customtkinter as ctk
# # # # import pyodbc
# # # # from PIL import Image, ImageTk
# # # # import datetime
# # # # import csv
# # # # from reportlab.lib.pagesizes import letter
# # # # from reportlab.pdfgen import canvas
# # # # import re

# # # # # Database connection
# # # # def connect_db():
# # # #     try:
# # # #         conn = pyodbc.connect(
# # # #             'DRIVER={ODBC Driver 17 for SQL Server};'
# # # #             'SERVER=localhost;'  # Replace with your SQL Server name if different
# # # #             'DATABASE=PrescriptionDB;'
# # # #             'Trusted_Connection=yes;'
# # # #         )
# # # #         return conn
# # # #     except Exception as e:
# # # #         messagebox.showerror("Error", f"Database connection failed: {str(e)}")
# # # #         return None

# # # # # Main Application
# # # # class PrescriptionSystem:
# # # #     def __init__(self, root):
# # # #         ctk.set_appearance_mode("light")
# # # #         ctk.set_default_color_theme("blue")
# # # #         self.root = root
# # # #         self.root.title("Digital Prescription System")
# # # #         self.root.geometry("1000x650")
# # # #         self.root.configure(bg="#E0F7FA")
# # # #         self.show_welcome()

# # # #     def show_welcome(self):
# # # #         self.frame = ctk.CTkFrame(self.root, fg_color=("#4FC3F7", "#0288D1"))
# # # #         self.frame.pack(fill="both", expand=True)

# # # #         try:
# # # #             img = Image.open("medical_logo.png")
# # # #             img = img.resize((200, 200), Image.LANCZOS)
# # # #             self.photo = ImageTk.PhotoImage(img)
# # # #             ctk.CTkLabel(self.frame, image=self.photo, text="").pack(pady=20)
# # # #         except:
# # # #             ctk.CTkLabel(self.frame, text="[Image Not Found]", text_color="red").pack(pady=20)

# # # #         ctk.CTkLabel(self.frame, text="Digital Prescription System", font=("Roboto", 28, "bold"), text_color="white").pack(pady=10)

# # # #         login_frame = ctk.CTkFrame(self.frame, fg_color="white", corner_radius=10)
# # # #         login_frame.pack(pady=20, padx=20)

# # # #         ctk.CTkLabel(login_frame, text="Username:", font=("Roboto", 14), text_color="black").grid(row=0, column=0, padx=10, pady=10, sticky="e")
# # # #         self.username_entry = ctk.CTkEntry(login_frame, font=("Roboto", 14), width=200, placeholder_text="Enter username")
# # # #         self.username_entry.grid(row=0, column=1, padx=10, pady=10)

# # # #         ctk.CTkLabel(login_frame, text="Password:", font=("Roboto", 14), text_color="black").grid(row=1, column=0, padx=10, pady=10, sticky="e")
# # # #         self.password_entry = ctk.CTkEntry(login_frame, font=("Roboto", 14), width=200, show="*", placeholder_text="Enter password")
# # # #         self.password_entry.grid(row=1, column=1, padx=10, pady=10)

# # # #         ctk.CTkButton(login_frame, text="Login", font=("Roboto", 14), fg_color="#0288D1", hover_color="#01579B", command=self.validate_login).grid(row=2, column=0, columnspan=2, pady=20)

# # # #     def validate_login(self):
# # # #         username = self.username_entry.get()
# # # #         password = self.password_entry.get()

# # # #         if not username or not password:
# # # #             messagebox.showwarning("Error", "Please enter both username and password!")
# # # #             return

# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("SELECT COUNT(*) FROM Users WHERE Username = ? AND Password = ?", (username, password))
# # # #                 count = cursor.fetchone()[0]
# # # #                 if count == 1:
# # # #                     self.show_main()
# # # #                 else:
# # # #                     messagebox.showerror("Error", "Invalid username or password!")
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Login failed: {str(e)}")
# # # #             finally:
# # # #                 conn.close()
# # # #         else:
# # # #             messagebox.showerror("Error", "Database connection failed!")

# # # #     def show_main(self):
# # # #         self.frame.destroy()
# # # #         self.frame = ctk.CTkFrame(self.root, fg_color="#E0F7FA")
# # # #         self.frame.pack(fill="both", expand=True)

# # # #         self.notebook = ctk.CTkTabview(self.frame, fg_color="#FFFFFF", segmented_button_selected_color="#0288D1")
# # # #         self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

# # # #         self.patient_tab = self.notebook.add("Patients")
# # # #         self.prescription_tab = self.notebook.add("Prescriptions")
# # # #         self.reports_tab = self.notebook.add("Reports")
# # # #         self.setup_patient_tab()
# # # #         self.setup_prescription_tab()
# # # #         self.setup_reports_tab()

# # # #     def setup_patient_tab(self):
# # # #         form = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
# # # #         form.pack(pady=10, padx=10, fill="x")

# # # #         fields = [("Name:", "p_name"), ("Age:", "p_age"), ("Gender:", "p_gender", ["Male", "Female", "Other"]), ("Phone:", "p_phone"), ("Address:", "p_address")]
# # # #         for i, (label, attr, *values) in enumerate(fields):
# # # #             ctk.CTkLabel(form, text=label, font=("Roboto", 12)).grid(row=i, column=0, padx=5, pady=5, sticky="e")
# # # #             if values:
# # # #                 setattr(self, attr, ctk.CTkComboBox(form, values=values[0], font=("Roboto", 12), width=200))
# # # #             else:
# # # #                 setattr(self, attr, ctk.CTkEntry(form, font=("Roboto", 12), width=200))
# # # #             getattr(self, attr).grid(row=i, column=1, padx=5, pady=5)

# # # #         btn_frame = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
# # # #         btn_frame.pack(pady=5)
# # # #         buttons = [("Add Patient", "#4CAF50", "#388E3C", self.add_patient), ("Update Patient", "#FFB300", "#F57C00", self.update_patient),
# # # #                    ("Delete Patient", "#F44336", "#D32F2F", self.delete_patient), ("Clear", "#757575", "#616161", self.clear_patient)]
# # # #         for text, fg, hover, cmd in buttons:
# # # #             ctk.CTkButton(btn_frame, text=text, font=("Roboto", 12), fg_color=fg, hover_color=hover, command=cmd).pack(side="left", padx=5)

# # # #         self.patient_tree = ttk.Treeview(self.patient_tab, columns=("ID", "Name", "Age", "Gender", "Phone", "Address"), show="headings")
# # # #         for col in self.patient_tree["columns"]:
# # # #             self.patient_tree.heading(col, text=col)
# # # #         self.patient_tree.pack(fill="both", expand=True, padx=10, pady=10)
# # # #         self.patient_tree.bind("<<TreeviewSelect>>", self.select_patient)
# # # #         self.load_patients()

# # # #     def setup_prescription_tab(self):
# # # #         form = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# # # #         form.pack(pady=10, padx=10, fill="x")

# # # #         fields = [("Patient:", "patient_combo", None), ("Medication:", "medication"), ("Dosage:", "dosage"), ("Doctor:", "doctor")]
# # # #         for i, (label, attr, *values) in enumerate(fields):
# # # #             ctk.CTkLabel(form, text=label, font=("Roboto", 12)).grid(row=i, column=0, padx=5, pady=5, sticky="e")
# # # #             if label == "Patient:":
# # # #                 setattr(self, attr, ctk.CTkComboBox(form, font=("Roboto", 12), width=200))
# # # #             else:
# # # #                 setattr(self, attr, ctk.CTkEntry(form, font=("Roboto", 12), width=200))
# # # #             getattr(self, attr).grid(row=i, column=1, padx=5, pady=5)
# # # #         self.load_patient_combo()

# # # #         btn_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# # # #         btn_frame.pack(pady=5)
# # # #         buttons = [("Add Prescription", "#4CAF50", "#388E3C", self.add_prescription), ("Update Prescription", "#FFB300", "#F57C00", self.update_prescription),
# # # #                    ("Delete Prescription", "#F44336", "#D32F2F", self.delete_prescription), ("Clear", "#757575", "#616161", self.clear_prescription),
# # # #                    ("Export CSV", "#0288D1", "#01579B", self.export_csv), ("Export PDF", "#0288D1", "#01579B", self.export_pdf)]
# # # #         for text, fg, hover, cmd in buttons:
# # # #             ctk.CTkButton(btn_frame, text=text, font=("Roboto", 12), fg_color=fg, hover_color=hover, command=cmd).pack(side="left", padx=5)

# # # #         search_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# # # #         search_frame.pack(pady=5)
# # # #         ctk.CTkLabel(search_frame, text="Search by Name/ID/Doctor:", font=("Roboto", 12)).pack(side="left", padx=5)
# # # #         self.search_entry = ctk.CTkEntry(search_frame, font=("Roboto", 12), width=150)
# # # #         self.search_entry.pack(side="left", padx=5)
# # # #         ctk.CTkButton(search_frame, text="Search", font=("Roboto", 12), fg_color="#1976D2", hover_color="#1565C0", command=self.search_prescription).pack(side="left", padx=5)

# # # #         self.prescription_tree = ttk.Treeview(self.prescription_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
# # # #         for col in self.prescription_tree["columns"]:
# # # #             self.prescription_tree.heading(col, text=col)
# # # #         self.prescription_tree.pack(fill="both", expand=True, padx=10, pady=10)
# # # #         self.prescription_tree.bind("<<TreeviewSelect>>", self.select_prescription)
# # # #         self.prescription_tree.bind("<Double-1>", self.show_prescription_details)
# # # #         self.load_prescriptions()

# # # #     def setup_reports_tab(self):
# # # #         ctk.CTkLabel(self.reports_tab, text="Prescriptions per Patient", font=("Roboto", 14, "bold")).pack(pady=5)
# # # #         self.count_tree = ttk.Treeview(self.reports_tab, columns=("ID", "Name", "PrescriptionCount"), show="headings")
# # # #         self.count_tree.heading("ID", text="ID")
# # # #         self.count_tree.heading("Name", text="Patient Name")
# # # #         self.count_tree.heading("PrescriptionCount", text="Prescriptions")
# # # #         self.count_tree.pack(fill="both", expand=True, padx=10, pady=5)

# # # #         ctk.CTkLabel(self.reports_tab, text="Recent Prescriptions (Last 30 Days)", font=("Roboto", 14, "bold")).pack(pady=5)
# # # #         self.recent_tree = ttk.Treeview(self.reports_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
# # # #         for col in self.recent_tree["columns"]:
# # # #             self.recent_tree.heading(col, text=col)
# # # #         self.recent_tree.pack(fill="both", expand=True, padx=10, pady=5)

# # # #         self.load_reports()

# # # #     def load_patients(self):
# # # #         for item in self.patient_tree.get_children():
# # # #             self.patient_tree.delete(item)
# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("SELECT PatientID, PatientName, Age, Gender, Phone, Address FROM Patients")
# # # #                 for row in cursor.fetchall():
# # # #                     self.patient_tree.insert("", "end", values=row)
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to load patients: {str(e)}")
# # # #             finally:
# # # #                 conn.close()

# # # #     def load_patient_combo(self):
# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("SELECT PatientID, PatientName FROM Patients")
# # # #                 patients = [(row[0], row[1]) for row in cursor.fetchall()]
# # # #                 self.patient_combo.configure(values=[f"{pid} - {name}" for pid, name in patients])
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to load patient combo: {str(e)}")
# # # #             finally:
# # # #                 conn.close()

# # # #     def load_prescriptions(self):
# # # #         for item in self.prescription_tree.get_children():
# # # #             self.prescription_tree.delete(item)
# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("""
# # # #                     SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # #                     FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # #                 """)
# # # #                 for row in cursor.fetchall():
# # # #                     self.prescription_tree.insert("", "end", values=row)
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to load prescriptions: {str(e)}")
# # # #             finally:
# # # #                 conn.close()

# # # #     def load_reports(self):
# # # #         for item in self.count_tree.get_children():
# # # #             self.count_tree.delete(item)
# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("""
# # # #                     SELECT pt.PatientID, pt.PatientName, COUNT(p.PrescriptionID) as PrescriptionCount
# # # #                     FROM Patients pt
# # # #                     LEFT JOIN Prescriptions p ON pt.PatientID = p.PatientID
# # # #                     GROUP BY pt.PatientID, pt.PatientName
# # # #                 """)
# # # #                 for row in cursor.fetchall():
# # # #                     self.count_tree.insert("", "end", values=row)
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to load patient counts: {str(e)}")
# # # #             finally:
# # # #                 conn.close()

# # # #         for item in self.recent_tree.get_children():
# # # #             self.recent_tree.delete(item)
# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("""
# # # #                     SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # #                     FROM Prescriptions p
# # # #                     JOIN Patients pt ON p.PatientID = pt.PatientID
# # # #                     WHERE p.PrescriptionDate >= DATEADD(day, -30, GETDATE())
# # # #                 """)
# # # #                 for row in cursor.fetchall():
# # # #                     self.recent_tree.insert("", "end", values=row)
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to load recent prescriptions: {str(e)}")
# # # #             finally:
# # # #                 conn.close()

# # # #     def check_duplicate_phone(self, phone, patient_id=None):
# # # #         conn = connect_db()
# # # #         if conn:
# # # #             cursor = conn.cursor()
# # # #             try:
# # # #                 if patient_id:
# # # #                     cursor.execute("SELECT COUNT(*) FROM Patients WHERE Phone = ? AND PatientID != ?", (phone, patient_id))
# # # #                 else:
# # # #                     cursor.execute("SELECT COUNT(*) FROM Patients WHERE Phone = ?", (phone,))
# # # #                 count = cursor.fetchone()[0]
# # # #                 return count > 0
# # # #             finally:
# # # #                 conn.close()
# # # #         return False

# # # #     def add_patient(self):
# # # #         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
# # # #         if not all([name, age, gender, phone, address]):
# # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # #             return
# # # #         if not re.match(r'^\d{10,15}$', phone):
# # # #             messagebox.showerror("Error", "Phone must be 10-15 digits!")
# # # #             return
# # # #         if self.check_duplicate_phone(phone):
# # # #             messagebox.showerror("Error", "Phone number already exists!")
# # # #             return
# # # #         try:
# # # #             age = int(age)
# # # #             if age <= 0 or age > 120:
# # # #                 raise ValueError
# # # #         except:
# # # #             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
# # # #             return

# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("INSERT INTO Patients (PatientName, Age, Gender, Phone, Address) VALUES (?, ?, ?, ?, ?)", (name, age, gender, phone, address))
# # # #                 conn.commit()
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to add patient: {str(e)}")
# # # #             finally:
# # # #                 conn.close()
# # # #             self.load_patients()
# # # #             self.load_patient_combo()
# # # #             self.load_reports()
# # # #             self.clear_patient()
# # # #             messagebox.showinfo("Success", "Patient added!")

# # # #     def update_patient(self):
# # # #         selected = self.patient_tree.selection()
# # # #         if not selected:
# # # #             messagebox.showwarning("Error", "Select a patient to update!")
# # # #             return
# # # #         patient_id = self.patient_tree.item(selected)["values"][0]
# # # #         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
# # # #         if not all([name, age, gender, phone, address]):
# # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # #             return
# # # #         if not re.match(r'^\d{10,15}$', phone):
# # # #             messagebox.showerror("Error", "Phone must be 10-15 digits!")
# # # #             return
# # # #         if self.check_duplicate_phone(phone, patient_id):
# # # #             messagebox.showerror("Error", "Phone number already exists!")
# # # #             return
# # # #         try:
# # # #             age = int(age)
# # # #             if age <= 0 or age > 120:
# # # #                 raise ValueError
# # # #         except:
# # # #             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
# # # #             return

# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("UPDATE Patients SET PatientName = ?, Age = ?, Gender = ?, Phone = ?, Address = ? WHERE PatientID = ?",
# # # #                                (name, age, gender, phone, address, patient_id))
# # # #                 conn.commit()
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to update patient: {str(e)}")
# # # #             finally:
# # # #                 conn.close()
# # # #             self.load_patients()
# # # #             self.load_patient_combo()
# # # #             self.load_reports()
# # # #             self.clear_patient()
# # # #             messagebox.showinfo("Success", "Patient updated!")

# # # #     def delete_patient(self):
# # # #         selected = self.patient_tree.selection()
# # # #         if not selected:
# # # #             messagebox.showwarning("Error", "Please select a patient to delete!")
# # # #             return
# # # #         patient_id = self.patient_tree.item(selected)["values"][0]
# # # #         patient_name = self.patient_tree.item(selected)["values"][1]
# # # #         if not messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete patient '{patient_name}' and all their prescriptions?"):
# # # #             return

# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("DELETE FROM Prescriptions WHERE PatientID = ?", (patient_id,))
# # # #                 cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
# # # #                 conn.commit()
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to delete patient: {str(e)}")
# # # #             finally:
# # # #                 conn.close()
# # # #             self.load_patients()
# # # #             self.load_patient_combo()
# # # #             self.load_reports()
# # # #             self.clear_patient()
# # # #             messagebox.showinfo("Success", f"Patient '{patient_name}' deleted!")

# # # #     def add_prescription(self):
# # # #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# # # #         if not all([patient, medication, dosage, doctor]):
# # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # #             return
# # # #         patient_id = patient.split(" - ")[0]
# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("INSERT INTO Prescriptions (PatientID, Medication, Dosage, Doctor, PrescriptionDate) VALUES (?, ?, ?, ?, ?)",
# # # #                                (patient_id, medication, dosage, doctor, datetime.date.today()))
# # # #                 conn.commit()
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to add prescription: {str(e)}")
# # # #             finally:
# # # #                 conn.close()
# # # #             self.load_prescriptions()
# # # #             self.load_reports()
# # # #             self.clear_prescription()
# # # #             messagebox.showinfo("Success", "Prescription added!")

# # # #     def update_prescription(self):
# # # #         selected = self.prescription_tree.selection()
# # # #         if not selected:
# # # #             messagebox.showwarning("Error", "Select a prescription to update!")
# # # #             return
# # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# # # #         if not all([patient, medication, dosage, doctor]):
# # # #             messagebox.showwarning("Error", "Fill all fields!")
# # # #             return
# # # #         patient_id = patient.split(" - ")[0]
# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("UPDATE Prescriptions SET PatientID = ?, Medication = ?, Dosage = ?, Doctor = ? WHERE PrescriptionID = ?",
# # # #                                (patient_id, medication, dosage, doctor, prescription_id))
# # # #                 conn.commit()
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to update prescription: {str(e)}")
# # # #             finally:
# # # #                 conn.close()
# # # #             self.load_prescriptions()
# # # #             self.load_reports()
# # # #             self.clear_prescription()
# # # #             messagebox.showinfo("Success", "Prescription updated!")

# # # #     def delete_prescription(self):
# # # #         selected = self.prescription_tree.selection()
# # # #         if not selected:
# # # #             messagebox.showwarning("Error", "Please select a prescription to delete!")
# # # #             return
# # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # #         patient_name = self.prescription_tree.item(selected)["values"][1]
# # # #         if not messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete prescription ID {prescription_id} for {patient_name}?"):
# # # #             return

# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("DELETE FROM Prescriptions WHERE PrescriptionID = ?", (prescription_id,))
# # # #                 conn.commit()
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to delete prescription: {str(e)}")
# # # #             finally:
# # # #                 conn.close()
# # # #             self.load_prescriptions()
# # # #             self.load_reports()
# # # #             self.clear_prescription()
# # # #             messagebox.showinfo("Success", f"Prescription ID {prescription_id} deleted!")

# # # #     def search_prescription(self):
# # # #         search_term = self.search_entry.get()
# # # #         for item in self.prescription_tree.get_children():
# # # #             self.prescription_tree.delete(item)
# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("""
# # # #                     SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # #                     FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # #                     WHERE pt.PatientName LIKE ? OR p.PrescriptionID LIKE ? OR p.Doctor LIKE ?
# # # #                 """, (f"%{search_term}%", f"%{search_term}%", f"%{search_term}%"))
# # # #                 for row in cursor.fetchall():
# # # #                     self.prescription_tree.insert("", "end", values=row)
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to search prescriptions: {str(e)}")
# # # #             finally:
# # # #                 conn.close()

# # # #     def show_prescription_details(self, event):
# # # #         selected = self.prescription_tree.selection()
# # # #         if not selected:
# # # #             return
# # # #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("""
# # # #                     SELECT p.PrescriptionID, pt.PatientName, pt.Age, pt.Gender, pt.Phone, pt.Address, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # #                     FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # #                     WHERE p.PrescriptionID = ?
# # # #                 """, (prescription_id,))
# # # #                 row = cursor.fetchone()
# # # #                 if row:
# # # #                     details = f"Prescription ID: {row[0]}\nPatient: {row[1]}\nAge: {row[2]}\nGender: {row[3]}\nPhone: {row[4]}\nAddress: {row[5]}\nMedication: {row[6]}\nDosage: {row[7]}\nDoctor: {row[8]}\nDate: {row[9]}"
# # # #                     messagebox.showinfo("Prescription Details", details)
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to show details: {str(e)}")
# # # #             finally:
# # # #                 conn.close()

# # # #     def export_csv(self):
# # # #         timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
# # # #         filename = f"prescriptions_export_{timestamp}.csv"
# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("""
# # # #                     SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # #                     FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # #                 """)
# # # #                 with open(filename, "w", newline="", encoding="utf-8") as f:
# # # #                     writer = csv.writer(f)
# # # #                     writer.writerow(["ID", "Patient", "Medication", "Dosage", "Doctor", "Date"])
# # # #                     writer.writerows(cursor.fetchall())
# # # #                 messagebox.showinfo("Success", f"Exported to {filename}!")
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to export CSV: {str(e)}")
# # # #             finally:
# # # #                 conn.close()

# # # #     def export_pdf(self):
# # # #         timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
# # # #         filename = f"prescriptions_export_{timestamp}.pdf"
# # # #         conn = connect_db()
# # # #         if conn:
# # # #             try:
# # # #                 cursor = conn.cursor()
# # # #                 cursor.execute("""
# # # #                     SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# # # #                     FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# # # #                 """)
# # # #                 c = canvas.Canvas(filename, pagesize=letter)
# # # #                 c.setFont("Helvetica-Bold", 14)
# # # #                 c.drawString(50, 750, "Digital Prescription System - Report")
# # # #                 c.setFont("Helvetica", 12)
# # # #                 c.drawString(50, 730, f"Generated on: {datetime.date.today()}")
# # # #                 c.drawString(50, 710, "-" * 100)
                
# # # #                 headers = ["ID", "Patient", "Medication", "Dosage", "Doctor", "Date"]
# # # #                 x_positions = [50, 80, 200, 300, 350, 450]
# # # #                 y = 690
# # # #                 c.setFont("Helvetica-Bold", 12)
# # # #                 for i, header in enumerate(headers):
# # # #                     c.drawString(x_positions[i], y, header)
# # # #                 c.setFont("Helvetica", 12)
# # # #                 y -= 20

# # # #                 for row in cursor.fetchall():
# # # #                     for i, value in enumerate(row):
# # # #                         c.drawString(x_positions[i], y, str(value))
# # # #                     y -= 20
# # # #                     if y < 50:
# # # #                         c.showPage()
# # # #                         c.setFont("Helvetica-Bold", 12)
# # # #                         y = 750
# # # #                         for i, header in enumerate(headers):
# # # #                             c.drawString(x_positions[i], y, header)
# # # #                         c.setFont("Helvetica", 12)
# # # #                         y -= 20
# # # #                 c.save()
# # # #                 messagebox.showinfo("Success", f"Exported to {filename}!")
# # # #             except Exception as e:
# # # #                 messagebox.showerror("Error", f"Failed to export PDF: {str(e)}")
# # # #             finally:
# # # #                 conn.close()

# # # #     def select_patient(self, event):
# # # #         selected = self.patient_tree.selection()
# # # #         if selected:
# # # #             values = self.patient_tree.item(selected)["values"]
# # # #             self.clear_patient()
# # # #             self.p_name.insert(0, values[1])
# # # #             self.p_age.insert(0, values[2])
# # # #             self.p_gender.set(values[3])
# # # #             self.p_phone.insert(0, values[4])
# # # #             self.p_address.insert(0, values[5])

# # # #     def clear_patient(self):
# # # #         self.p_name.delete(0, tk.END)
# # # #         self.p_age.delete(0, tk.END)
# # # #         self.p_gender.set("")
# # # #         self.p_phone.delete(0, tk.END)
# # # #         self.p_address.delete(0, tk.END)

# # # #     def select_prescription(self, event):
# # # #         selected = self.prescription_tree.selection()
# # # #         if selected:
# # # #             values = self.prescription_tree.item(selected)["values"]
# # # #             self.clear_prescription()
# # # #             self.patient_combo.set(f"{values[0]} - {values[1]}")  # Adjust based on your data structure
# # # #             self.medication.insert(0, values[2])
# # # #             self.dosage.insert(0, values[3])
# # # #             self.doctor.insert(0, values[4])

# # # #     def clear_prescription(self):
# # # #         self.patient_combo.set("")
# # # #         self.medication.delete(0, tk.END)
# # # #         self.dosage.delete(0, tk.END)
# # # #         self.doctor.delete(0, tk.END)

# # # # if __name__ == "__main__":
# # # #     root = ctk.CTk()
# # # #     app = PrescriptionSystem(root)
# # # #     root.mainloop()

# # import tkinter as tk
# # from tkinter import ttk, messagebox
# # import customtkinter as ctk
# # import pyodbc
# # from PIL import Image, ImageTk
# # import datetime
# # import csv
# # from reportlab.lib.pagesizes import letter
# # from reportlab.pdfgen import canvas
# # import re

# # # Database connection
# # def connect_db():
# #     try:
# #         conn = pyodbc.connect(
# #             'DRIVER={ODBC Driver 17 for SQL Server};'
# #             'SERVER=localhost;'  # Replace with your SQL Server name if different
# #             'DATABASE=PrescriptionDB;'
# #             'Trusted_Connection=yes;'
# #         )
# #         return conn
# #     except Exception as e:
# #         messagebox.showerror("Error", f"Database connection failed: {str(e)}")
# #         return None

# # # Main Application
# # class PrescriptionSystem:
# #     def __init__(self, root):
# #         ctk.set_appearance_mode("light")
# #         ctk.set_default_color_theme("blue")
# #         self.root = root
# #         self.root.title("Digital Prescription System")
# #         self.root.geometry("1000x650")
# #         self.root.configure(bg="#E0F7FA")
# #         self.show_welcome()

# #     def show_welcome(self):
# #         self.frame = ctk.CTkFrame(self.root, fg_color=("#1B3A49", "#1D5472"))
# #         self.frame.pack(fill="both", expand=True)

# #         try:
# #             img = Image.open("medical_logo.png")
# #             img = img.resize((200, 200), Image.LANCZOS)
# #             self.photo = ImageTk.PhotoImage(img)
# #             ctk.CTkLabel(self.frame, image=self.photo, text="").pack(pady=20)
# #         except:
# #             ctk.CTkLabel(self.frame, text="[Image Not Found]", text_color="red").pack(pady=20)

# #         ctk.CTkLabel(self.frame, text="Digital Prescription System", font=("Roboto", 28, "bold"), text_color="white").pack(pady=10)

# #         login_frame = ctk.CTkFrame(self.frame, fg_color="white", corner_radius=10)
# #         login_frame.pack(pady=20, padx=20)

# #         ctk.CTkLabel(login_frame, text="Username:", font=("Roboto", 14), text_color="black").grid(row=0, column=0, padx=10, pady=10, sticky="e")
# #         self.username_entry = ctk.CTkEntry(login_frame, font=("Roboto", 14), width=200, placeholder_text="Enter username")
# #         self.username_entry.grid(row=0, column=1, padx=10, pady=10)

# #         ctk.CTkLabel(login_frame, text="Password:", font=("Roboto", 14), text_color="black").grid(row=1, column=0, padx=10, pady=10, sticky="e")
# #         self.password_entry = ctk.CTkEntry(login_frame, font=("Roboto", 14), width=200, show="*", placeholder_text="Enter password")
# #         self.password_entry.grid(row=1, column=1, padx=10, pady=10)

# #         ctk.CTkButton(login_frame, text="Login", font=("Roboto", 14), fg_color="#1B3746", hover_color="#586168", command=self.validate_login).grid(row=2, column=0, columnspan=2, pady=20)

# #     def validate_login(self):
# #         username = self.username_entry.get()
# #         password = self.password_entry.get()

# #         if not username or not password:
# #             messagebox.showwarning("Error", "Please enter both username and password!")
# #             return

# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("SELECT COUNT(*) FROM Users WHERE Username = ? AND Password = ?", (username, password))
# #                 count = cursor.fetchone()[0]
# #                 if count == 1:
# #                     self.show_main()
# #                 else:
# #                     messagebox.showerror("Error", "Invalid username or password!")
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Login failed: {str(e)}")
# #             finally:
# #                 conn.close()
# #         else:
# #             messagebox.showerror("Error", "Database connection failed!")

# #     def show_main(self):
# #         self.frame.destroy()
# #         self.frame = ctk.CTkFrame(self.root, fg_color="#E0F7FA")
# #         self.frame.pack(fill="both", expand=True)

# #         self.notebook = ctk.CTkTabview(self.frame, fg_color="#FFFFFF", segmented_button_selected_color="#162F3D")
# #         self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

# #         self.patient_tab = self.notebook.add("Patients")
# #         self.prescription_tab = self.notebook.add("Prescriptions")
# #         self.reports_tab = self.notebook.add("Reports")
# #         self.setup_patient_tab()
# #         self.setup_prescription_tab()
# #         self.setup_reports_tab()

# #     def setup_patient_tab(self):
# #         form = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
# #         form.pack(pady=10, padx=10, fill="x")

# #         fields = [("Name:", "p_name"), ("Age:", "p_age"), ("Gender:", "p_gender", ["Male", "Female", "Other"]), ("Phone:", "p_phone"), ("Address:", "p_address")]
# #         for i, (label, attr, *values) in enumerate(fields):
# #             ctk.CTkLabel(form, text=label, font=("Roboto", 12)).grid(row=i, column=0, padx=5, pady=5, sticky="e")
# #             if values:
# #                 setattr(self, attr, ctk.CTkComboBox(form, values=values[0], font=("Roboto", 12), width=200))
# #             else:
# #                 setattr(self, attr, ctk.CTkEntry(form, font=("Roboto", 12), width=200))
# #             getattr(self, attr).grid(row=i, column=1, padx=5, pady=5)

# #         btn_frame = ctk.CTkFrame(self.patient_tab, fg_color="#FFFFFF")
# #         btn_frame.pack(pady=5)
# #         buttons = [("Add Patient", "#8A4091", "#101D11", self.add_patient), ("Update Patient", "#FFB300", "#F57C00", self.update_patient),
# #                    ("Delete Patient", "#000000", "#CA9B9B", self.delete_patient), ("Clear", "#757575", "#616161", self.clear_patient)]
# #         for text, fg, hover, cmd in buttons:
# #             ctk.CTkButton(btn_frame, text=text, font=("Roboto", 12), fg_color=fg, hover_color=hover, command=cmd).pack(side="left", padx=5)

# #         self.patient_tree = ttk.Treeview(self.patient_tab, columns=("ID", "Name", "Age", "Gender", "Phone", "Address"), show="headings")
# #         for col in self.patient_tree["columns"]:
# #             self.patient_tree.heading(col, text=col)
# #         self.patient_tree.pack(fill="both", expand=True, padx=10, pady=10)
# #         self.patient_tree.bind("<<TreeviewSelect>>", self.select_patient)
# #         self.load_patients()

# #     def setup_prescription_tab(self):
# #         form = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# #         form.pack(pady=10, padx=10, fill="x")

# #         fields = [("Patient:", "patient_combo", None), ("Medication:", "medication"), ("Dosage:", "dosage"), ("Doctor:", "doctor")]
# #         for i, (label, attr, *values) in enumerate(fields):
# #             ctk.CTkLabel(form, text=label, font=("Roboto", 12)).grid(row=i, column=0, padx=5, pady=5, sticky="e")
# #             if label == "Patient:":
# #                 setattr(self, attr, ctk.CTkComboBox(form, font=("Roboto", 12), width=200))
# #             else:
# #                 setattr(self, attr, ctk.CTkEntry(form, font=("Roboto", 12), width=200))
# #             getattr(self, attr).grid(row=i, column=1, padx=5, pady=5)
# #         self.load_patient_combo()

# #         btn_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# #         btn_frame.pack(pady=5)
# #         buttons = [("Add Prescription", "#4CAF50", "#388E3C", self.add_prescription), ("Update Prescription", "#FFB300", "#F57C00", self.update_prescription),
# #                    ("Delete Prescription", "#F44336", "#D32F2F", self.delete_prescription), ("Clear", "#757575", "#616161", self.clear_prescription),
# #                    ("Export CSV", "#0288D1", "#01579B", self.export_csv), ("Export PDF", "#0288D1", "#01579B", self.export_pdf)]
# #         for text, fg, hover, cmd in buttons:
# #             ctk.CTkButton(btn_frame, text=text, font=("Roboto", 12), fg_color=fg, hover_color=hover, command=cmd).pack(side="left", padx=5)

# #         search_frame = ctk.CTkFrame(self.prescription_tab, fg_color="#FFFFFF")
# #         search_frame.pack(pady=5)
# #         ctk.CTkLabel(search_frame, text="Search by Name/ID/Doctor:", font=("Roboto", 12)).pack(side="left", padx=5)
# #         self.search_entry = ctk.CTkEntry(search_frame, font=("Roboto", 12), width=150)
# #         self.search_entry.pack(side="left", padx=5)
# #         ctk.CTkButton(search_frame, text="Search", font=("Roboto", 12), fg_color="#1976D2", hover_color="#1565C0", command=self.search_prescription).pack(side="left", padx=5)

# #         self.prescription_tree = ttk.Treeview(self.prescription_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
# #         for col in self.prescription_tree["columns"]:
# #             self.prescription_tree.heading(col, text=col)
# #         self.prescription_tree.pack(fill="both", expand=True, padx=10, pady=10)
# #         self.prescription_tree.bind("<<TreeviewSelect>>", self.select_prescription)
# #         self.prescription_tree.bind("<Double-1>", self.show_prescription_details)
# #         self.load_prescriptions()

# #     def setup_reports_tab(self):
# #         ctk.CTkLabel(self.reports_tab, text="Prescriptions per Patient", font=("Roboto", 14, "bold")).pack(pady=5)
# #         self.count_tree = ttk.Treeview(self.reports_tab, columns=("ID", "Name", "PrescriptionCount"), show="headings")
# #         self.count_tree.heading("ID", text="ID")
# #         self.count_tree.heading("Name", text="Patient Name")
# #         self.count_tree.heading("PrescriptionCount", text="Prescriptions")
# #         self.count_tree.pack(fill="both", expand=True, padx=10, pady=5)

# #         ctk.CTkLabel(self.reports_tab, text="Recent Prescriptions (Last 30 Days)", font=("Roboto", 14, "bold")).pack(pady=5)
# #         self.recent_tree = ttk.Treeview(self.reports_tab, columns=("ID", "Patient", "Medication", "Dosage", "Doctor", "Date"), show="headings")
# #         for col in self.recent_tree["columns"]:
# #             self.recent_tree.heading(col, text=col)
# #         self.recent_tree.pack(fill="both", expand=True, padx=10, pady=5)

# #         self.load_reports()

# #     def load_patients(self):
# #         for item in self.patient_tree.get_children():
# #             self.patient_tree.delete(item)
# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("SELECT PatientID, PatientName, Age, Gender, Phone, Address FROM Patients")
# #                 rows = cursor.fetchall()
# #                 print(f"Fetched rows: {rows}")  # Debug: Print raw data
# #                 for row in rows:
# #                     if len(row) == 6:  # Ensure row has expected 6 columns
# #                         self.patient_tree.insert("", "end", values=row)
# #                     else:
# #                         print(f"Skipping malformed row: {row}")
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to load patients: {str(e)}")
# #                 print(f"Error details: {str(e)}")  # Debug: Print full error
# #             finally:
# #                 conn.close()

# #     def load_patient_combo(self):
# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("SELECT PatientID, PatientName FROM Patients")
# #                 patients = [(row[0], row[1]) for row in cursor.fetchall()]
# #                 self.patient_combo.configure(values=[f"{pid} - {name}" for pid, name in patients])
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to load patient combo: {str(e)}")
# #             finally:
# #                 conn.close()

# #     def load_prescriptions(self):
# #         for item in self.prescription_tree.get_children():
# #             self.prescription_tree.delete(item)
# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("""
# #                     SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# #                     FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# #                 """)
# #                 for row in cursor.fetchall():
# #                     self.prescription_tree.insert("", "end", values=row)
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to load prescriptions: {str(e)}")
# #             finally:
# #                 conn.close()

# #     def load_reports(self):
# #         for item in self.count_tree.get_children():
# #             self.count_tree.delete(item)
# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("""
# #                     SELECT pt.PatientID, pt.PatientName, COUNT(p.PrescriptionID) as PrescriptionCount
# #                     FROM Patients pt
# #                     LEFT JOIN Prescriptions p ON pt.PatientID = p.PatientID
# #                     GROUP BY pt.PatientID, pt.PatientName
# #                 """)
# #                 for row in cursor.fetchall():
# #                     self.count_tree.insert("", "end", values=row)
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to load patient counts: {str(e)}")
# #             finally:
# #                 conn.close()

# #         for item in self.recent_tree.get_children():
# #             self.recent_tree.delete(item)
# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("""
# #                     SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# #                     FROM Prescriptions p
# #                     JOIN Patients pt ON p.PatientID = pt.PatientID
# #                     WHERE p.PrescriptionDate >= DATEADD(day, -30, GETDATE())
# #                 """)
# #                 for row in cursor.fetchall():
# #                     self.recent_tree.insert("", "end", values=row)
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to load recent prescriptions: {str(e)}")
# #             finally:
# #                 conn.close()

# #     def check_duplicate_phone(self, phone, patient_id=None):
# #         conn = connect_db()
# #         if conn:
# #             cursor = conn.cursor()
# #             try:
# #                 if patient_id:
# #                     cursor.execute("SELECT COUNT(*) FROM Patients WHERE Phone = ? AND PatientID != ?", (phone, patient_id))
# #                 else:
# #                     cursor.execute("SELECT COUNT(*) FROM Patients WHERE Phone = ?", (phone,))
# #                 count = cursor.fetchone()[0]
# #                 return count > 0
# #             finally:
# #                 conn.close()
# #         return False

# #     def add_patient(self):
# #         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
# #         if not all([name, age, gender, phone, address]):
# #             messagebox.showwarning("Error", "Fill all fields!")
# #             return
# #         # if not re.match(r'^\d{10,15}$', phone):
# #         #     messagebox.showerror("Error", "Phone must be 10-15 digits!")
# #         #     return
# #         # if self.check_duplicate_phone(phone):
# #         #     messagebox.showerror("Error", "Phone number already exists!")
# #         #     return
# #         try:
# #             age = int(age)
# #             if age <= 0 or age > 120:
# #                 raise ValueError
# #         except:
# #             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
# #             return

# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("INSERT INTO Patients (PatientName, Age, Gender, Phone, Address) VALUES (?, ?, ?, ?, ?)", (name, age, gender, phone, address))
# #                 conn.commit()
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to add patient: {str(e)}")
# #             finally:
# #                 conn.close()
# #             self.load_patients()
# #             self.load_patient_combo()
# #             self.load_reports()
# #             self.clear_patient()
# #             messagebox.showinfo("Success", "Patient added!")

# #     def update_patient(self):
# #         selected = self.patient_tree.selection()
# #         if not selected:
# #             messagebox.showwarning("Error", "Select a patient to update!")
# #             return
# #         patient_id = self.patient_tree.item(selected)["values"][0]
# #         name, age, gender, phone, address = self.p_name.get(), self.p_age.get(), self.p_gender.get(), self.p_phone.get(), self.p_address.get()
# #         if not all([name, age, gender, phone, address]):
# #             messagebox.showwarning("Error", "Fill all fields!")
# #             return
# #         if not re.match(r'^\d{10,15}$', phone):
# #             messagebox.showerror("Error", "Phone must be 10-15 digits!")
# #             return
# #         if self.check_duplicate_phone(phone, patient_id):
# #             messagebox.showerror("Error", "Phone number already exists!")
# #             return
# #         try:
# #             age = int(age)
# #             if age <= 0 or age > 120:
# #                 raise ValueError
# #         except:
# #             messagebox.showerror("Error", "Age must be a valid number (1-120)!")
# #             return

# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("UPDATE Patients SET PatientName = ?, Age = ?, Gender = ?, Phone = ?, Address = ? WHERE PatientID = ?",
# #                                (name, age, gender, phone, address, patient_id))
# #                 conn.commit()
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to update patient: {str(e)}")
# #             finally:
# #                 conn.close()
# #             self.load_patients()
# #             self.load_patient_combo()
# #             self.load_reports()
# #             self.clear_patient()
# #             messagebox.showinfo("Success", "Patient updated!")

# #     def delete_patient(self):
# #         selected = self.patient_tree.selection()
# #         if not selected:
# #             messagebox.showwarning("Error", "Please select a patient to delete!")
# #             return
# #         patient_id = self.patient_tree.item(selected)["values"][0]
# #         patient_name = self.patient_tree.item(selected)["values"][1]
# #         if not messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete patient '{patient_name}' and all their prescriptions?"):
# #             return

# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("DELETE FROM Prescriptions WHERE PatientID = ?", (patient_id,))
# #                 cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
# #                 conn.commit()
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to delete patient: {str(e)}")
# #             finally:
# #                 conn.close()
# #             self.load_patients()
# #             self.load_patient_combo()
# #             self.load_reports()
# #             self.clear_patient()
# #             messagebox.showinfo("Success", f"Patient '{patient_name}' deleted!")

# #     def add_prescription(self):
# #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# #         if not all([patient, medication, dosage, doctor]):
# #             messagebox.showwarning("Error", "Fill all fields!")
# #             return
# #         patient_id = patient.split(" - ")[0]
# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("INSERT INTO Prescriptions (PatientID, Medication, Dosage, Doctor, PrescriptionDate) VALUES (?, ?, ?, ?, ?)",
# #                                (patient_id, medication, dosage, doctor, datetime.date.today()))
# #                 conn.commit()
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to add prescription: {str(e)}")
# #             finally:
# #                 conn.close()
# #             self.load_prescriptions()
# #             self.load_reports()
# #             self.clear_prescription()
# #             messagebox.showinfo("Success", "Prescription added!")

# #     def update_prescription(self):
# #         selected = self.prescription_tree.selection()
# #         if not selected:
# #             messagebox.showwarning("Error", "Select a prescription to update!")
# #             return
# #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# #         patient, medication, dosage, doctor = self.patient_combo.get(), self.medication.get(), self.dosage.get(), self.doctor.get()
# #         if not all([patient, medication, dosage, doctor]):
# #             messagebox.showwarning("Error", "Fill all fields!")
# #             return
# #         patient_id = patient.split(" - ")[0]
# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("UPDATE Prescriptions SET PatientID = ?, Medication = ?, Dosage = ?, Doctor = ? WHERE PrescriptionID = ?",
# #                                (patient_id, medication, dosage, doctor, prescription_id))
# #                 conn.commit()
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to update prescription: {str(e)}")
# #             finally:
# #                 conn.close()
# #             self.load_prescriptions()
# #             self.load_reports()
# #             self.clear_prescription()
# #             messagebox.showinfo("Success", "Prescription updated!")

# #     def delete_prescription(self):
# #         selected = self.prescription_tree.selection()
# #         if not selected:
# #             messagebox.showwarning("Error", "Please select a prescription to delete!")
# #             return
# #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# #         patient_name = self.prescription_tree.item(selected)["values"][1]
# #         if not messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete prescription ID {prescription_id} for {patient_name}?"):
# #             return

# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("DELETE FROM Prescriptions WHERE PrescriptionID = ?", (prescription_id,))
# #                 conn.commit()
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to delete prescription: {str(e)}")
# #             finally:
# #                 conn.close()
# #             self.load_prescriptions()
# #             self.load_reports()
# #             self.clear_prescription()
# #             messagebox.showinfo("Success", f"Prescription ID {prescription_id} deleted!")

# #     def search_prescription(self):
# #         search_term = self.search_entry.get()
# #         for item in self.prescription_tree.get_children():
# #             self.prescription_tree.delete(item)
# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("""
# #                     SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# #                     FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# #                     WHERE pt.PatientName LIKE ? OR p.PrescriptionID LIKE ? OR p.Doctor LIKE ?
# #                 """, (f"%{search_term}%", f"%{search_term}%", f"%{search_term}%"))
# #                 for row in cursor.fetchall():
# #                     self.prescription_tree.insert("", "end", values=row)
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to search prescriptions: {str(e)}")
# #             finally:
# #                 conn.close()

# #     def show_prescription_details(self, event):
# #         selected = self.prescription_tree.selection()
# #         if not selected:
# #             return
# #         prescription_id = self.prescription_tree.item(selected)["values"][0]
# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("""
# #                     SELECT p.PrescriptionID, pt.PatientName, pt.Age, pt.Gender, pt.Phone, pt.Address, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# #                     FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# #                     WHERE p.PrescriptionID = ?
# #                 """, (prescription_id,))
# #                 row = cursor.fetchone()
# #                 if row:
# #                     details = f"Prescription ID: {row[0]}\nPatient: {row[1]}\nAge: {row[2]}\nGender: {row[3]}\nPhone: {row[4]}\nAddress: {row[5]}\nMedication: {row[6]}\nDosage: {row[7]}\nDoctor: {row[8]}\nDate: {row[9]}"
# #                     messagebox.showinfo("Prescription Details", details)
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to show details: {str(e)}")
# #             finally:
# #                 conn.close()

# #     def export_csv(self):
# #         timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
# #         filename = f"prescriptions_export_{timestamp}.csv"
# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("""
# #                     SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# #                     FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# #                 """)
# #                 with open(filename, "w", newline="", encoding="utf-8") as f:
# #                     writer = csv.writer(f)
# #                     writer.writerow(["ID", "Patient", "Medication", "Dosage", "Doctor", "Date"])
# #                     writer.writerows(cursor.fetchall())
# #                 messagebox.showinfo("Success", f"Exported to {filename}!")
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to export CSV: {str(e)}")
# #             finally:
# #                 conn.close()

# #     def export_pdf(self):
# #         timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
# #         filename = f"prescriptions_export_{timestamp}.pdf"
# #         conn = connect_db()
# #         if conn:
# #             try:
# #                 cursor = conn.cursor()
# #                 cursor.execute("""
# #                     SELECT p.PrescriptionID, pt.PatientName, p.Medication, p.Dosage, p.Doctor, p.PrescriptionDate
# #                     FROM Prescriptions p JOIN Patients pt ON p.PatientID = pt.PatientID
# #                 """)
# #                 c = canvas.Canvas(filename, pagesize=letter)
# #                 c.setFont("Helvetica-Bold", 14)
# #                 c.drawString(50, 750, "Digital Prescription System - Report")
# #                 c.setFont("Helvetica", 12)
# #                 c.drawString(50, 730, f"Generated on: {datetime.date.today()}")
# #                 c.drawString(50, 710, "-" * 100)
                
# #                 headers = ["ID", "Patient", "Medication", "Dosage", "Doctor", "Date"]
# #                 x_positions = [50, 80, 200, 300, 350, 450]
# #                 y = 690
# #                 c.setFont("Helvetica-Bold", 12)
# #                 for i, header in enumerate(headers):
# #                     c.drawString(x_positions[i], y, header)
# #                 c.setFont("Helvetica", 12)
# #                 y -= 20

# #                 for row in cursor.fetchall():
# #                     for i, value in enumerate(row):
# #                         c.drawString(x_positions[i], y, str(value))
# #                     y -= 20
# #                     if y < 50:
# #                         c.showPage()
# #                         c.setFont("Helvetica-Bold", 12)
# #                         y = 750
# #                         for i, header in enumerate(headers):
# #                             c.drawString(x_positions[i], y, header)
# #                         c.setFont("Helvetica", 12)
# #                         y -= 20
# #                 c.save()
# #                 messagebox.showinfo("Success", f"Exported to {filename}!")
# #             except Exception as e:
# #                 messagebox.showerror("Error", f"Failed to export PDF: {str(e)}")
# #             finally:
# #                 conn.close()

# #     def select_patient(self, event):
# #         selected = self.patient_tree.selection()
# #         if selected:
# #             values = self.patient_tree.item(selected)["values"]
# #             self.clear_patient()
# #             self.p_name.insert(0, values[1])
# #             self.p_age.insert(0, values[2])
# #             self.p_gender.set(values[3])
# #             self.p_phone.insert(0, values[4])
# #             self.p_address.insert(0, values[5])

# #     def clear_patient(self):
# #         self.p_name.delete(0, tk.END)
# #         self.p_age.delete(0, tk.END)
# #         self.p_gender.set("")
# #         self.p_phone.delete(0, tk.END)
# #         self.p_address.delete(0, tk.END)

# #     def select_prescription(self, event):
# #         selected = self.prescription_tree.selection()
# #         if selected:
# #             values = self.prescription_tree.item(selected)["values"]
# #             self.clear_prescription()
# #             self.patient_combo.set(f"{values[0]} - {values[1]}")  # Adjust based on your data structure
# #             self.medication.insert(0, values[2])
# #             self.dosage.insert(0, values[3])
# #             self.doctor.insert(0, values[4])

# #     def clear_prescription(self):
# #         self.patient_combo.set("")
# #         self.medication.delete(0, tk.END)
# #         self.dosage.delete(0, tk.END)
# #         self.doctor.delete(0, tk.END)

# # if __name__ == "__main__":
# #     root = ctk.CTk()
# #     app = PrescriptionSystem(root)
# #     root.mainloop()