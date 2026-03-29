
import tkinter as tk
from tkinter import messagebox, ttk
import pyodbc
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import datetime

# Database Connection Function
def connect_db():
    try:
        conn = pyodbc.connect(
            'DRIVER={ODBC Driver 17 for SQL Server};'
            'SERVER=localhost;'  # Replace with your server name (e.g., DESKTOP-XXXXX)
            'DATABASE=Prescription;'
            'Trusted_Connection=yes;'
        )
        print("Database connected successfully!")
        return conn
    except Exception as e:
        print(f"Database connection failed: {e}")
        messagebox.showerror("Error", f"Database connection failed: {e}\nCheck your SQL Server setup.")
        return None

# Main Application Class
class PrescriptionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Prescription System")
        self.root.geometry("900x700")
        self.root.configure(bg="#2c3e50")  # Dark background
        self.current_user = None
        self.current_user_type = None
        self.current_doctor_id = None
        print("Initializing application...")
        self.create_login_screen()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        print("Window cleared.")

    # Login Screen
    def create_login_screen(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
        frame.pack(expand=True, padx=20, pady=20)

        tk.Label(frame, text="Digital Prescription System", font=("Arial", 30, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=30)
        tk.Label(frame, text="Username", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
        self.username = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
        self.username.pack(pady=10)

        tk.Label(frame, text="Password", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
        self.password = tk.Entry(frame, show="*", font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
        self.password.pack(pady=10)

        tk.Button(frame, text="Login", command=self.login, bg="#3498db", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=20)
        print("Login screen created.")

    def login(self):
        username = self.username.get()
        password = self.password.get()
        print(f"Attempting login with username: {username}")

        credentials = {
            "doctor1": {"user_id": 1, "user_type": "Doctor"},
            "doctor2": {"user_id": 1, "user_type": "Doctor"},
            "patient1": {"user_id": 2, "user_type": "Patient"},
            "pharmacist1": {"user_id": 3, "user_type": "Pharmacist"},
            "admin1": {"user_id": 4, "user_type": "Admin"}
        }
        if username in credentials and password == "pass123":
            self.current_user = credentials[username]["user_id"]
            self.current_user_type = credentials[username]["user_type"]
            if self.current_user_type == "Doctor":
                conn = connect_db()
                if conn:
                    cursor = conn.cursor()
                    try:
                        cursor.execute("SELECT DoctorID FROM Doctors WHERE UserID = ?", (self.current_user,))
                        doctor = cursor.fetchone()
                        self.current_doctor_id = doctor[0] if doctor else None
                        if not self.current_doctor_id:
                            messagebox.showerror("Error", "Doctor profile not found!")
                            return
                    except Exception as e:
                        messagebox.showerror("Error", f"Login error: {e}")
                    finally:
                        conn.close()
            self.create_dashboard()
        else:
            messagebox.showerror("Error", "Invalid username or password!")
        print(f"Login result: User type - {self.current_user_type}, User ID - {self.current_user}")

    def create_dashboard(self):
        if self.current_user_type == "Doctor":
            self.create_doctor_dashboard()
        elif self.current_user_type == "Patient":
            self.create_patient_dashboard()
        elif self.current_user_type == "Pharmacist":
            self.create_pharmacist_dashboard()
        elif self.current_user_type == "Admin":
            self.create_admin_dashboard()
        print(f"Dashboard created for {self.current_user_type}")

    # Doctor Dashboard
    def create_doctor_dashboard(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Doctor Dashboard", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
        tk.Button(frame, text="👤 Add Patient", command=self.add_patient_screen, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
        tk.Button(frame, text="👁️ View Patients", command=self.view_patients, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
        tk.Button(frame, text="💊 Create Prescription", command=self.create_prescription_screen, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
        tk.Button(frame, text="📋 View Prescriptions", command=self.view_prescriptions, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
        tk.Button(frame, text="🚪 Logout", command=self.create_login_screen, bg="#e74c3c", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#c0392b").pack(pady=10)
        print("Doctor dashboard created.")

    # Add Patient Screen
    def add_patient_screen(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
        frame.pack(expand=True)

        tk.Label(frame, text="Add New Patient", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
        tk.Label(frame, text="Name", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
        self.patient_name = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
        self.patient_name.pack(pady=10)

        tk.Label(frame, text="Age", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
        self.patient_age = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
        self.patient_age.pack(pady=10)

        tk.Label(frame, text="Gender", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
        self.gender_var = tk.StringVar(value="Male")
        tk.Radiobutton(frame, text="Male", variable=self.gender_var, value="Male", font=("Arial", 12), bg="#34495e", fg="#ecf0f1", selectcolor="#34495e").pack()
        tk.Radiobutton(frame, text="Female", variable=self.gender_var, value="Female", font=("Arial", 12), bg="#34495e", fg="#ecf0f1", selectcolor="#34495e").pack()

        # tk.Label(frame, text="Disease", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
        # self.patient_disease = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
        # self.patient_disease.pack(pady=10)

        tk.Button(frame, text="💾 Save Patient", command=self.save_patient, bg="#2ecc71", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#27ae60").pack(pady=20)
        tk.Button(frame, text="↩️ Back", command=self.create_doctor_dashboard, bg="#3498db", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#2980b9").pack()
        print("Add patient screen created.")

    def save_patient(self):
        name = self.patient_name.get()
        age = self.patient_age.get()
        gender = self.gender_var.get()
        print(f"Saving patient: Name={name}, Age={age}, Gender={gender}")

        if not all([name, age, gender]):
            messagebox.showerror("Error", "All fields are required!")
            return

        try:
            age = int(age)
        except ValueError:
            messagebox.showerror("Error", "Age must be a valid number!")
            return

        conn = connect_db()
        if not conn:
            return

        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO Users (UserType, Username, Password, Email, Phone) VALUES (?, ?, ?, ?, ?)",
                ("Patient", f"patient_{name}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}", "pass123", f"{name}@example.com", "1234567890")
            )
            cursor.execute("SELECT @@IDENTITY")
            user_id = cursor.fetchone()[0]
            print(f"Inserted UserID: {user_id}")

            cursor.execute(
                "INSERT INTO Patients (UserID, Name, Age, Gender, Address) VALUES (?, ?, ?, ?, ?)",
                (user_id, name, age, gender, "")
            )
            conn.commit()
            print(f"Inserted Patient with UserID: {user_id}, Name: {name}")
            messagebox.showinfo("Success", "Patient added successfully!")
            self.create_doctor_dashboard()
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"Database error: {e}")
            print(f"Database error details: {e}")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")
            print(f"General error details: {e}")
        finally:
            if conn:
                conn.close()

    # Edit Patient Screen
    def edit_patient_screen(self, patient_id):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
        frame.pack(expand=True)

        conn = connect_db()
        if not conn:
            return

        cursor = conn.cursor()
        try:
            cursor.execute("SELECT Name, Age, Gender FROM Patients WHERE PatientID = ?", (patient_id,))
            patient = cursor.fetchone()
            if not patient:
                messagebox.showerror("Error", "Patient not found!")
                return

            name, age, gender = patient
            tk.Label(frame, text="Edit Patient", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
            tk.Label(frame, text="Name", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
            self.edit_name = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
            self.edit_name.insert(0, name)
            self.edit_name.pack(pady=10)

            tk.Label(frame, text="Age", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
            self.edit_age = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
            self.edit_age.insert(0, str(age))
            self.edit_age.pack(pady=10)

            tk.Label(frame, text="Gender", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
            self.edit_gender_var = tk.StringVar(value=gender)
            tk.Radiobutton(frame, text="Male", variable=self.edit_gender_var, value="Male", font=("Arial", 12), bg="#34495e", fg="#ecf0f1", selectcolor="#34495e").pack()
            tk.Radiobutton(frame, text="Female", variable=self.edit_gender_var, value="Female", font=("Arial", 12), bg="#34495e", fg="#ecf0f1", selectcolor="#34495e").pack()

            # tk.Label(frame, text="Disease", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
            # self.patient_disease = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
            # self.patient_disease.pack(pady=10)
            tk.Button(frame, text="💾 Update Patient", command=lambda: self.update_patient(patient_id), bg="#2ecc71", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#27ae60").pack(pady=20)
            tk.Button(frame, text="↩️ Back", command=self.view_patients, bg="#3498db", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#2980b9").pack()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch patient: {e}")
        finally:
            if conn:
                conn.close()
        print(f"Edit patient screen created for PatientID: {patient_id}")

    def update_patient(self, patient_id):
        name = self.edit_name.get()
        age = self.edit_age.get()
        gender = self.edit_gender_var.get()
        print(f"Updating patient: PatientID={patient_id}, Name={name}, Age={age}, Gender={gender}")

        if not all([name, age, gender]):
            messagebox.showerror("Error", "All fields are required!")
            return

        try:
            age = int(age)
        except ValueError:
            messagebox.showerror("Error", "Age must be a valid number!")
            return

        conn = connect_db()
        if not conn:
            return

        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE Patients SET Name = ?, Age = ?, Gender = ? WHERE PatientID = ?",
                (name, age, gender, patient_id)
            )
            conn.commit()
            print(f"Updated PatientID: {patient_id} with Name: {name}")
            messagebox.showinfo("Success", "Patient updated successfully!")
            self.view_patients()
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"Database error: {e}")
            print(f"Database error details: {e}")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")
            print(f"General error details: {e}")
        finally:
            if conn:
                conn.close()

    # Delete Patient
    def delete_patient(self, patient_id):
        print(f"Attempting to delete patient with PatientID: {patient_id}")
        conn = connect_db()
        if not conn:
            print("Failed to connect to database in delete_patient.")
            return

        cursor = conn.cursor()
        try:
            # First, check if the patient exists
            cursor.execute("SELECT UserID FROM Patients WHERE PatientID = ?", (patient_id,))
            patient = cursor.fetchone()
            if not patient:
                messagebox.showerror("Error", "Patient not found!")
                print(f"PatientID {patient_id} not found in Patients table.")
                return
            user_id = patient[0]
            print(f"Found PatientID: {patient_id} with associated UserID: {user_id}")

            # Delete related PrescriptionDetails records
            cursor.execute("""
                DELETE FROM PrescriptionDetails
                WHERE PrescriptionID IN (SELECT PrescriptionID FROM Prescriptions WHERE PatientID = ?)
            """, (patient_id,))
            print(f"Deleted PrescriptionDetails for PatientID: {patient_id}, rows affected: {cursor.rowcount}")

            # Delete related Prescriptions records
            cursor.execute("DELETE FROM Prescriptions WHERE PatientID = ?", (patient_id,))
            print(f"Deleted Prescriptions for PatientID: {patient_id}, rows affected: {cursor.rowcount}")

            # Delete the patient record
            cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
            if cursor.rowcount == 0:
                messagebox.showerror("Error", "Failed to delete patient record!")
                print(f"Failed to delete PatientID: {patient_id} from Patients table.")
            else:
                print(f"Deleted PatientID: {patient_id} from Patients table.")

            # Delete the associated user record
            cursor.execute("DELETE FROM Users WHERE UserID = ?", (user_id,))
            if cursor.rowcount == 0:
                messagebox.showerror("Error", "Failed to delete associated user record!")
                print(f"Failed to delete UserID: {user_id} from Users table.")
            else:
                print(f"Deleted UserID: {user_id} from Users table.")

            conn.commit()
            messagebox.showinfo("Success", "Patient and all related records deleted successfully!")
            self.view_patients()
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"Database error during deletion: {str(e)}")
            print(f"Database error during deletion: {str(e)}")
            conn.rollback()
        except Exception as e:
            messagebox.showerror("Error", f"Unexpected error during deletion: {str(e)}")
            print(f"Unexpected error during deletion: {str(e)}")
            conn.rollback()
        finally:
            if conn:
                conn.close()
                print("Database connection closed in delete_patient.")
   
    # View Patients
    def view_patients(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Patient List", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
        tree = ttk.Treeview(frame, columns=("ID", "Name", "Age", "Gender","Disease", "Edit", "Delete"), show="headings")
        tree.heading("ID", text="Patient ID")
        tree.heading("Name", text="Name")
        tree.heading("Age", text="Age")
        tree.heading("Gender", text="Gender")
        # tree.heading("Disease", text="Disease")
        tree.heading("Edit", text="Edit")
        tree.heading("Delete", text="Delete")
        tree.column("Edit", anchor="center", width=50)
        tree.column("Delete", anchor="center", width=50)
        tree.pack(fill="both", expand=True)

        conn = connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute("SELECT PatientID, Name, Age, Gender,  FROM Patients")
                for row in cursor.fetchall():
                    tree.insert("", "end", values=(row[0], row[1], row[2], row[3], "✏️", "🗑️"))
                    tree.bind("<Button-1>", lambda event, t=tree: self.on_tree_click(event, t))
            except Exception as e:
                messagebox.showerror("Error", f"Failed to fetch patients: {e}")
                print(f"Fetch error: {e}")
            finally:
                conn.close()

        tk.Button(frame, text="↩️ Back", command=self.create_doctor_dashboard, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
        print("View patients screen created.")

    def on_tree_click(self, event, tree):
        item = tree.identify_row(event.y)
        if item:
            column = tree.identify_column(event.x)
            patient_id = tree.item(item, "values")[0]
            if column == "#5":  # Edit column
                self.edit_patient_screen(int(patient_id))
            elif column == "#6":  # Delete column
                if messagebox.askyesno("Confirm", "Are you sure you want to delete this patient?"):
                    self.delete_patient(int(patient_id))

    # Create Prescription Screen
    def create_prescription_screen(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
        frame.pack(expand=True)

        tk.Label(frame, text="Create Prescription", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)

        patient_ids = []
        conn = connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute("SELECT PatientID FROM Patients")
                patient_ids = [str(row[0]) for row in cursor.fetchall()]
            except Exception as e:
                messagebox.showerror("Error", f"Failed to fetch patient IDs: {e}")
            finally:
                conn.close()

        tk.Label(frame, text="Patient ID", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
        self.patient_id = tk.StringVar()
        if patient_ids:
            self.patient_id.set(patient_ids[0])
        else:
            self.patient_id.set("No Patients Available")
        patient_id_menu = tk.OptionMenu(frame, self.patient_id, *patient_ids)
        patient_id_menu.config(font=("Arial", 12), width=27, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
        patient_id_menu.pack(pady=10)

        tk.Label(frame, text="Medicine Name", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
        self.medicine_name = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
        self.medicine_name.pack(pady=10)

        tk.Label(frame, text="Dosage", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
        self.dosage = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
        self.dosage.pack(pady=10)

        tk.Label(frame, text="Frequency", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
        self.frequency = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
        self.frequency.pack(pady=10)

        tk.Label(frame, text="Duration", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
        self.duration = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
        self.duration.pack(pady=10)

        self.medicine_list = []
        tk.Button(frame, text="➕ Add Medicine", command=self.add_medicine, bg="#e67e22", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#d35400").pack(pady=10)
        tk.Button(frame, text="💾 Save Prescription", command=self.save_prescription, bg="#2ecc71", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#27ae60").pack(pady=10)
        tk.Button(frame, text="↩️ Back", command=self.create_doctor_dashboard, bg="#3498db", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#2980b9").pack()
        print("Create prescription screen created.")

    def add_medicine(self):
        medicine_name = self.medicine_name.get()
        dosage = self.dosage.get()
        frequency = self.frequency.get()
        duration = self.duration.get()
        print(f"Adding medicine: {medicine_name}, Dosage={dosage}, Frequency={frequency}, Duration={duration}")

        if not all([medicine_name, dosage, frequency, duration]):
            messagebox.showerror("Error", "All medicine fields are required!")
            return

        self.medicine_list.append((medicine_name, dosage, frequency, duration))
        messagebox.showinfo("Success", "Medicine added to list!")
        self.medicine_name.delete(0, tk.END)
        self.dosage.delete(0, tk.END)
        self.frequency.delete(0, tk.END)
        self.duration.delete(0, tk.END)

    def save_prescription(self):
        patient_id = self.patient_id.get()
        print(f"Saving prescription for PatientID: {patient_id}, Medicines: {self.medicine_list}")
        if not self.medicine_list or patient_id == "No Patients Available":
            messagebox.showerror("Error", "Add at least one medicine and select a valid Patient ID!")
            return

        conn = connect_db()
        if not conn:
            return

        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO Prescriptions (PatientID, DoctorID, DateIssued, Status) VALUES (?, ?, ?, ?)",
                (int(patient_id), self.current_doctor_id, datetime.datetime.now(), "Pending")
            )
            cursor.execute("SELECT @@IDENTITY")
            prescription_id = cursor.fetchone()[0]
            print(f"Inserted PrescriptionID: {prescription_id}")

            for medicine in self.medicine_list:
                cursor.execute(
                    "INSERT INTO PrescriptionDetails (PrescriptionID, MedicineName, Dosage, Frequency, Duration) VALUES (?, ?, ?, ?, ?)",
                    (prescription_id, medicine[0], medicine[1], medicine[2], medicine[3])
                )
            conn.commit()
            print(f"Inserted {len(self.medicine_list)} medicines for PrescriptionID: {prescription_id}")
            self.generate_prescription_pdf(prescription_id, patient_id, self.medicine_list)
            messagebox.showinfo("Success", "Prescription saved and PDF generated!")
            self.medicine_list.clear()
            self.create_doctor_dashboard()
        except pyodbc.Error as e:
            messagebox.showerror("Error", f"Database error: {e}")
            print(f"Database error details: {e}")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")
            print(f"General error details: {e}")
        finally:
            if conn:
                conn.close()

    def generate_prescription_pdf(self, prescription_id, patient_id, medicines):
        conn = connect_db()
        if not conn:
            return

        cursor = conn.cursor()
        try:
            cursor.execute("SELECT Name FROM Patients WHERE PatientID = ?", (patient_id,))
            patient_name = cursor.fetchone()[0]
            print(f"Fetched Patient Name: {patient_name}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch patient name: {e}")
            return
        finally:
            conn.close()

        try:
            pdf_file = f"prescription_{prescription_id}.pdf"
            c = canvas.Canvas(pdf_file, pagesize=letter)
            c.setFont("Helvetica-Bold", 16)
            c.drawString(100, 750, "Digital Prescription System")
            c.setFont("Helvetica", 12)
            c.drawString(100, 730, f"Prescription ID: {prescription_id}")
            c.drawString(100, 710, f"Patient: {patient_name}")
            c.drawString(100, 690, f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            y = 660
            for medicine in medicines:
                c.drawString(100, y, f"Medicine: {medicine[0]}, Dosage: {medicine[1]}, Frequency: {medicine[2]}, Duration: {medicine[3]}")
                y -= 20
            c.save()
            print(f"Generated PDF: {pdf_file}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate PDF: {e}")
            print(f"PDF generation error: {e}")

    # View Prescriptions with Search
    def view_prescriptions(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Prescription History", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
        tk.Label(frame, text="Search by Patient ID or Date (YYYY-MM-DD)", font=("Arial", 12), bg="#34495e", fg="#ecf0f1").pack()
        self.search_var = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
        self.search_var.pack(pady=10)
        tk.Button(frame, text="🔍 Search", command=self.search_prescriptions, bg="#e67e22", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#d35400").pack(pady=10)

        self.tree = ttk.Treeview(frame, columns=("ID", "Patient", "Date", "Status"), show="headings")
        self.tree.heading("ID", text="Prescription ID")
        self.tree.heading("Patient", text="Patient Name")
        self.tree.heading("Date", text="Date Issued")
        self.tree.heading("Status", text="Status")
        # self.tree.heading("Disease", text="Disease")

        self.tree.pack(fill="both", expand=True)

        conn = connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                if self.current_user_type == "Doctor":
                    query = """
                        SELECT p.PrescriptionID, pt.Name, p.DateIssued, p.Status
                        FROM Prescriptions p
                        JOIN Patients pt ON p.PatientID = pt.PatientID
                        WHERE p.DoctorID = ?
                    """
                    cursor.execute(query, (self.current_doctor_id,))
                elif self.current_user_type == "Patient":
                    query = """
                        SELECT p.PrescriptionID, pt.Name, p.DateIssued, p.Status
                        FROM Prescriptions p
                        JOIN Patients pt ON p.PatientID = pt.PatientID
                        JOIN Users u ON pt.UserID = u.UserID
                        WHERE u.UserID = ?
                    """
                    cursor.execute(query, (self.current_user,))
                else:
                    query = """
                        SELECT p.PrescriptionID, pt.Name, p.DateIssued, p.Status
                        FROM Prescriptions p
                        JOIN Patients pt ON p.PatientID = pt.PatientID
                    """
                    cursor.execute(query)
                for row in cursor.fetchall():
                    self.tree.insert("", "end", values=(row[0], row[1], row[2].strftime('%Y-%m-%d %H:%M:%S'), row[3]))
                    print(f"Fetched Prescription: {row}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to fetch prescriptions: {e}")
                print(f"Fetch error: {e}")
            finally:
                conn.close()

        tk.Button(frame, text="↩️ Back", command=self.create_dashboard, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
        print("View prescriptions screen created.")

    def search_prescriptions(self):
        search_term = self.search_var.get()
        print(f"Searching prescriptions with term: {search_term}")
        for item in self.tree.get_children():
            self.tree.delete(item)

        conn = connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                if search_term.isdigit():
                    query = """
                        SELECT p.PrescriptionID, pt.Name, p.DateIssued, p.Status
                        FROM Prescriptions p
                        JOIN Patients pt ON p.PatientID = pt.PatientID
                        WHERE p.PrescriptionID = ? OR pt.PatientID = ?
                    """
                    cursor.execute(query, (int(search_term), int(search_term)))
                else:
                    try:
                        datetime.datetime.strptime(search_term, '%Y-%m-%d')
                        query = """
                            SELECT p.PrescriptionID, pt.Name, p.DateIssued, p.Status
                            FROM Prescriptions p
                            JOIN Patients pt ON p.PatientID = pt.PatientID
                            WHERE CONVERT(date, p.DateIssued) = ?
                        """
                        cursor.execute(query, (search_term,))
                    except ValueError:
                        messagebox.showerror("Error", "Invalid date format! Use YYYY-MM-DD.")
                        return
                for row in cursor.fetchall():
                    self.tree.insert("", "end", values=(row[0], row[1], row[2].strftime('%Y-%m-%d %H:%M:%S'), row[3]))
                    print(f"Search Result: {row}")
            except Exception as e:
                messagebox.showerror("Error", f"Search failed: {e}")
                print(f"Search error: {e}")
            finally:
                conn.close()

    # Patient Dashboard
    def create_patient_dashboard(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Patient Dashboard", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
        tk.Button(frame, text="📋 View Prescriptions", command=self.view_prescriptions, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
        tk.Button(frame, text="🚪 Logout", command=self.create_login_screen, bg="#e74c3c", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#c0392b").pack(pady=10)
        print("Patient dashboard created.")

    # Pharmacist Dashboard
    def create_pharmacist_dashboard(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Pharmacist Dashboard", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
        tk.Label(frame, text="Prescription ID to Verify", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
        self.verify_prescription_id = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
        self.verify_prescription_id.pack(pady=10)
        tk.Button(frame, text="✅ Mark as Dispensed", command=self.mark_dispensed, bg="#2ecc71", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#27ae60").pack(pady=10)
        tk.Button(frame, text="📋 View Prescriptions", command=self.view_prescriptions, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
        tk.Button(frame, text="🚪 Logout", command=self.create_login_screen, bg="#e74c3c", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#c0392b").pack(pady=10)
        print("Pharmacist dashboard created.")

    def mark_dispensed(self):
        prescription_id = self.verify_prescription_id.get()
        print(f"Marking prescription as dispensed: ID={prescription_id}")
        if not prescription_id:
            messagebox.showerror("Error", "Please enter a Prescription ID!")
            return

        conn = connect_db()
        if not conn:
            return

        cursor = conn.cursor()
        try:
            cursor.execute("UPDATE Prescriptions SET Status = 'Dispensed' WHERE PrescriptionID = ?", (int(prescription_id),))
            if cursor.rowcount == 0:
                messagebox.showerror("Error", "Prescription ID not found!")
            else:
                conn.commit()
                print(f"Marked PrescriptionID {prescription_id} as Dispensed")
                messagebox.showinfo("Success", "Prescription marked as dispensed!")
            self.create_pharmacist_dashboard()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update prescription: {e}")
            print(f"Update error: {e}")
        finally:
            if conn:
                conn.close()

    # Admin Dashboard
    def create_admin_dashboard(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Admin Dashboard", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
        tk.Button(frame, text="📊 View Analytics", command=self.view_analytics, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
        tk.Button(frame, text="🚪 Logout", command=self.create_login_screen, bg="#e74c3c", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#c0392b").pack(pady=10)
        print("Admin dashboard created.")

    # Analytics
    def view_analytics(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text="Prescription Analytics", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)

        conn = connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute("""
                    SELECT d.Name, COUNT(p.PrescriptionID) as PrescriptionCount
                    FROM Doctors d
                    LEFT JOIN Prescriptions p ON d.DoctorID = p.DoctorID
                    GROUP BY d.Name
                """)
                data = cursor.fetchall()
                doctors = [row[0] for row in data if row[0]]
                counts = [row[1] for row in data if row[0]]

                fig, ax = plt.subplots(figsize=(6, 4))
                ax.bar(doctors, counts, color="#3498db")
                ax.set_xlabel("Doctors")
                ax.set_ylabel("Number of Prescriptions")
                ax.set_title("Prescriptions Issued by Doctor")
                ax.tick_params(axis='x', rotation=45)

                canvas = FigureCanvasTkAgg(fig, master=frame)
                canvas.draw()
                canvas.get_tk_widget().pack(fill="both", expand=True)
                print(f"Generated Analytics for Doctors: {doctors}, Counts: {counts}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to generate analytics: {e}")
                print(f"Analytics error: {e}")
            finally:
                conn.close()

        tk.Button(frame, text="↩️ Back", command=self.create_admin_dashboard, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
        print("Analytics screen created.")

# Run Application
if __name__ == "__main__":
    print("Starting application...")
    root = tk.Tk()
    app = PrescriptionApp(root)
    root.mainloop()
    print("Application closed.")
    

# import tkinter as tk
# from tkinter import messagebox, ttk
# import pyodbc
# from reportlab.lib.pagesizes import letter
# from reportlab.pdfgen import canvas
# import matplotlib
# matplotlib.use('TkAgg')
# import matplotlib.pyplot as plt
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
# import datetime

# # Database Connection Function
# def connect_db():
#     try:
#         conn = pyodbc.connect(
#             'DRIVER={ODBC Driver 17 for SQL Server};'
#             'SERVER=localhost;'
#             'DATABASE=Prescription;'
#             'Trusted_Connection=yes;'
#         )
#         print("Database connected successfully!")
#         return conn
#     except Exception as e:
#         print(f"Database connection failed: {e}")
#         messagebox.showerror("Error", f"Database connection failed: {e}\nCheck your SQL Server setup.")
#         return None

# # Main Application Class
# class PrescriptionApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Digital Prescription System")
#         self.root.geometry("900x700")
#         self.root.configure(bg="#2c3e50")
#         self.current_user = None
#         self.current_user_type = None
#         self.current_doctor_id = None
#         print("Initializing application...")
#         self.create_login_screen()

#     def clear_window(self):
#         for widget in self.root.winfo_children():
#             widget.destroy()
#         print("Window cleared.")

#     # Login Screen
#     def create_login_screen(self):
#         self.clear_window()
#         frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
#         frame.pack(expand=True, padx=20, pady=20)

#         tk.Label(frame, text="Digital Prescription System", font=("Arial", 30, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=30)
#         tk.Label(frame, text="Username", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#         self.username = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#         self.username.pack(pady=10)

#         tk.Label(frame, text="Password", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#         self.password = tk.Entry(frame, show="*", font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#         self.password.pack(pady=10)

#         tk.Button(frame, text="Login", command=self.login, bg="#3498db", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=20)
#         print("Login screen created.")

#     def login(self):
#         username = self.username.get()
#         password = self.password.get()
#         print(f"Attempting login with username: {username}")

#         credentials = {
#             "doctor1": {"user_id": 1, "user_type": "Doctor"},
#             "patient1": {"user_id": 2, "user_type": "Patient"},
#             "pharmacist1": {"user_id": 3, "user_type": "Pharmacist"},
#             "admin1": {"user_id": 4, "user_type": "Admin"}
#         }
#         if username in credentials and password == "pass123":
#             self.current_user = credentials[username]["user_id"]
#             self.current_user_type = credentials[username]["user_type"]
#             if self.current_user_type == "Doctor":
#                 conn = connect_db()
#                 if conn:
#                     cursor = conn.cursor()
#                     try:
#                         cursor.execute("SELECT DoctorID FROM Doctors WHERE UserID = ?", (self.current_user,))
#                         doctor = cursor.fetchone()
#                         self.current_doctor_id = doctor[0] if doctor else None
#                         if not self.current_doctor_id:
#                             messagebox.showerror("Error", "Doctor profile not found!")
#                             return
#                     except Exception as e:
#                         messagebox.showerror("Error", f"Login error: {e}")
#                     finally:
#                         conn.close()
#             self.create_dashboard()
#         else:
#             messagebox.showerror("Error", "Invalid username or password!")
#         print(f"Login result: User type - {self.current_user_type}, User ID - {self.current_user}")

#     def create_dashboard(self):
#         if self.current_user_type == "Doctor":
#             self.create_doctor_dashboard()
#         elif self.current_user_type == "Patient":
#             self.create_patient_dashboard()
#         elif self.current_user_type == "Pharmacist":
#             self.create_pharmacist_dashboard()
#         elif self.current_user_type == "Admin":
#             self.create_admin_dashboard()
#         print(f"Dashboard created for {self.current_user_type}")

#     # Doctor Dashboard
#     def create_doctor_dashboard(self):
#         self.clear_window()
#         frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
#         frame.pack(expand=True, fill="both")

#         tk.Label(frame, text="Doctor Dashboard", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
#         tk.Button(frame, text="👤 Add Patient", command=self.add_patient_screen, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
#         tk.Button(frame, text="👁️ View Patients", command=self.view_patients, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
#         tk.Button(frame, text="💊 Create Prescription", command=self.create_prescription_screen, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
#         tk.Button(frame, text="📋 View Prescriptions", command=self.view_prescriptions, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
#         tk.Button(frame, text="🚪 Logout", command=self.create_login_screen, bg="#e74c3c", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#c0392b").pack(pady=10)
#         print("Doctor dashboard created.")

#     # Add Patient Screen
#     def add_patient_screen(self):
#         self.clear_window()
#         frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
#         frame.pack(expand=True)

#         tk.Label(frame, text="Add New Patient", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
#         tk.Label(frame, text="Name", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#         self.patient_name = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#         self.patient_name.pack(pady=10)

#         tk.Label(frame, text="Age", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#         self.patient_age = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#         self.patient_age.pack(pady=10)

#         tk.Label(frame, text="Gender", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#         self.gender_var = tk.StringVar(value="Male")
#         tk.Radiobutton(frame, text="Male", variable=self.gender_var, value="Male", font=("Arial", 12), bg="#34495e", fg="#ecf0f1", selectcolor="#34495e").pack()
#         tk.Radiobutton(frame, text="Female", variable=self.gender_var, value="Female", font=("Arial", 12), bg="#34495e", fg="#ecf0f1", selectcolor="#34495e").pack()

#         tk.Label(frame, text="Disease", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#         self.patient_disease = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#         self.patient_disease.pack(pady=10)

#         tk.Button(frame, text="💾 Save Patient", command=self.save_patient, bg="#2ecc71", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#27ae60").pack(pady=20)
#         tk.Button(frame, text="↩️ Back", command=self.create_doctor_dashboard, bg="#3498db", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#2980b9").pack()
#         print("Add patient screen created.")

#     def save_patient(self):
#         name = self.patient_name.get()
#         age = self.patient_age.get()
#         gender = self.gender_var.get()
#         disease = self.patient_disease.get()
#         print(f"Saving patient: Name={name}, Age={age}, Gender={gender}, Disease={disease}")

#         if not all([name, age, gender, disease]):
#             messagebox.showerror("Error", "All fields are required!")
#             return

#         try:
#             age = int(age)
#         except ValueError:
#             messagebox.showerror("Error", "Age must be a valid number!")
#             return

#         conn = connect_db()
#         if not conn:
#             return

#         cursor = conn.cursor()
#         try:
#             cursor.execute(
#                 "INSERT INTO Users (UserType, Username, Password, Email, Phone) VALUES (?, ?, ?, ?, ?)",
#                 ("Patient", f"patient_{name}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}", "pass123", f"{name}@example.com", "1234567890")
#             )
#             cursor.execute("SELECT @@IDENTITY")
#             user_id = cursor.fetchone()[0]
#             print(f"Inserted UserID: {user_id}")

#             cursor.execute(
#                 "INSERT INTO Patients (UserID, Name, Age, Gender, Address, Disease) VALUES (?, ?, ?, ?, ?, ?)",
#                 (user_id, name, age, gender, "", disease)
#             )
#             conn.commit()
#             print(f"Inserted Patient with UserID: {user_id}, Name: {name}, Disease: {disease}")
#             messagebox.showinfo("Success", "Patient added successfully!")
#             self.create_doctor_dashboard()
#         except pyodbc.Error as e:
#             messagebox.showerror("Error", f"Database error: {e}")
#             print(f"Database error details: {e}")
#         except Exception as e:
#             messagebox.showerror("Error", f"Error: {e}")
#             print(f"General error details: {e}")
#         finally:
#             if conn:
#                 conn.close()

#     # Edit Patient Screen
#     def edit_patient_screen(self, patient_id):
#         self.clear_window()
#         frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
#         frame.pack(expand=True)

#         conn = connect_db()
#         if not conn:
#             return

#         cursor = conn.cursor()
#         try:
#             cursor.execute("SELECT Name, Age, Gender, Disease FROM Patients WHERE PatientID = ?", (patient_id,))
#             patient = cursor.fetchone()
#             if not patient:
#                 messagebox.showerror("Error", "Patient not found!")
#                 return

#             name, age, gender, disease = patient
#             tk.Label(frame, text="Edit Patient", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
#             tk.Label(frame, text="Name", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#             self.edit_name = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#             self.edit_name.insert(0, name)
#             self.edit_name.pack(pady=10)

#             tk.Label(frame, text="Age", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#             self.edit_age = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#             self.edit_age.insert(0, str(age))
#             self.edit_age.pack(pady=10)

#             tk.Label(frame, text="Gender", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#             self.edit_gender_var = tk.StringVar(value=gender)
#             tk.Radiobutton(frame, text="Male", variable=self.edit_gender_var, value="Male", font=("Arial", 12), bg="#34495e", fg="#ecf0f1", selectcolor="#34495e").pack()
#             tk.Radiobutton(frame, text="Female", variable=self.edit_gender_var, value="Female", font=("Arial", 12), bg="#34495e", fg="#ecf0f1", selectcolor="#34495e").pack()

#             tk.Label(frame, text="Disease", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#             self.edit_disease = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#             self.edit_disease.insert(0, disease if disease else "")
#             self.edit_disease.pack(pady=10)

#             tk.Button(frame, text="💾 Update Patient", command=lambda: self.update_patient(patient_id), bg="#2ecc71", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#27ae60").pack(pady=20)
#             tk.Button(frame, text="↩️ Back", command=self.view_patients, bg="#3498db", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#2980b9").pack()
#         except Exception as e:
#             messagebox.showerror("Error", f"Failed to fetch patient: {e}")
#         finally:
#             if conn:
#                 conn.close()
#         print(f"Edit patient screen created for PatientID: {patient_id}")

#     def update_patient(self, patient_id):
#         name = self.edit_name.get()
#         age = self.edit_age.get()
#         gender = self.edit_gender_var.get()
#         disease = self.edit_disease.get()
#         print(f"Updating patient: PatientID={patient_id}, Name={name}, Age={age}, Gender={gender}, Disease={disease}")

#         if not all([name, age, gender, disease]):
#             messagebox.showerror("Error", "All fields are required!")
#             return

#         try:
#             age = int(age)
#         except ValueError:
#             messagebox.showerror("Error", "Age must be a valid number!")
#             return

#         conn = connect_db()
#         if not conn:
#             return

#         cursor = conn.cursor()
#         try:
#             cursor.execute(
#                 "UPDATE Patients SET Name = ?, Age = ?, Gender = ?, Disease = ? WHERE PatientID = ?",
#                 (name, age, gender, disease, patient_id)
#             )
#             conn.commit()
#             print(f"Updated PatientID: {patient_id} with Name: {name}, Disease: {disease}")
#             messagebox.showinfo("Success", "Patient updated successfully!")
#             self.view_patients()
#         except pyodbc.Error as e:
#             messagebox.showerror("Error", f"Database error: {e}")
#             print(f"Database error details: {e}")
#         except Exception as e:
#             messagebox.showerror("Error", f"Error: {e}")
#             print(f"General error details: {e}")
#         finally:
#             if conn:
#                 conn.close()

#     # Delete Patient
#     def delete_patient(self, patient_id):
#         print(f"Attempting to delete patient with PatientID: {patient_id}")
#         conn = connect_db()
#         if not conn:
#             print("Failed to connect to database in delete_patient.")
#             return

#         cursor = conn.cursor()
#         try:
#             cursor.execute("SELECT UserID FROM Patients WHERE PatientID = ?", (patient_id,))
#             patient = cursor.fetchone()
#             if not patient:
#                 messagebox.showerror("Error", "Patient not found!")
#                 print(f"PatientID {patient_id} not found in Patients table.")
#                 return
#             user_id = patient[0]
#             print(f"Found PatientID: {patient_id} with associated UserID: {user_id}")

#             cursor.execute("""
#                 DELETE FROM PrescriptionDetails
#                 WHERE PrescriptionID IN (SELECT PrescriptionID FROM Prescriptions WHERE PatientID = ?)
#             """, (patient_id,))
#             print(f"Deleted PrescriptionDetails for PatientID: {patient_id}, rows affected: {cursor.rowcount}")

#             cursor.execute("DELETE FROM Prescriptions WHERE PatientID = ?", (patient_id,))
#             print(f"Deleted Prescriptions for PatientID: {patient_id}, rows affected: {cursor.rowcount}")

#             cursor.execute("DELETE FROM Patients WHERE PatientID = ?", (patient_id,))
#             if cursor.rowcount == 0:
#                 messagebox.showerror("Error", "Failed to delete patient record!")
#                 print(f"Failed to delete PatientID: {patient_id} from Patients table.")
#             else:
#                 print(f"Deleted PatientID: {patient_id} from Patients table.")

#             cursor.execute("DELETE FROM Users WHERE UserID = ?", (user_id,))
#             if cursor.rowcount == 0:
#                 messagebox.showerror("Error", "Failed to delete associated user record!")
#                 print(f"Failed to delete UserID: {user_id} from Users table.")
#             else:
#                 print(f"Deleted UserID: {user_id} from Users table.")

#             conn.commit()
#             messagebox.showinfo("Success", "Patient and all related records deleted successfully!")
#             self.view_patients()
#         except pyodbc.Error as e:
#             messagebox.showerror("Error", f"Database error during deletion: {str(e)}")
#             print(f"Database error during deletion: {str(e)}")
#             conn.rollback()
#         except Exception as e:
#             messagebox.showerror("Error", f"Unexpected error during deletion: {str(e)}")
#             print(f"Unexpected error during deletion: {str(e)}")
#             conn.rollback()
#         finally:
#             if conn:
#                 conn.close()
#                 print("Database connection closed in delete_patient.")

#     # View Patients
#     def view_patients(self):
#         self.clear_window()
#         frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
#         frame.pack(expand=True, fill="both")

#         tk.Label(frame, text="Patient List", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
#         tree = ttk.Treeview(frame, columns=("ID", "Name", "Age", "Gender", "Disease", "Edit", "Delete"), show="headings")
#         tree.heading("ID", text="Patient ID")
#         tree.heading("Name", text="Name")
#         tree.heading("Age", text="Age")
#         tree.heading("Gender", text="Gender")
#         tree.heading("Disease", text="Disease")
#         tree.heading("Edit", text="Edit")
#         tree.heading("Delete", text="Delete")
#         tree.column("Edit", anchor="center", width=50)
#         tree.column("Delete", anchor="center", width=50)
#         tree.column("Disease", anchor="center", width=100)
#         tree.pack(fill="both", expand=True)

#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             try:
#                 cursor.execute("SELECT PatientID, Name, Age, Gender, Disease FROM Patients")
#                 for row in cursor.fetchall():
#                     tree.insert("", "end", values=(row[0], row[1], row[2], row[3], row[4], "✏️", "🗑️"))
#                     tree.bind("<Button-1>", lambda event, t=tree: self.on_tree_click(event, t))
#             except Exception as e:
#                 messagebox.showerror("Error", f"Failed to fetch patients: {e}")
#                 print(f"Fetch error: {e}")
#             finally:
#                 conn.close()

#         tk.Button(frame, text="↩️ Back", command=self.create_doctor_dashboard, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pady=10)
#         print("View patients screen created.")

#     def on_tree_click(self, event, tree):
#         item = tree.identify_row(event.y)
#         if item:
#             column = tree.identify_column(event.x)
#             patient_id = tree.item(item, "values")[0]
#             if column == "#6":  # Edit column
#                 self.edit_patient_screen(int(patient_id))
#             elif column == "#7":  # Delete column
#                 if messagebox.askyesno("Confirm", "Are you sure you want to delete this patient?"):
#                     self.delete_patient(int(patient_id))

#     # Create Prescription Screen
#     def create_prescription_screen(self):
#         self.clear_window()
#         frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
#         frame.pack(expand=True)

#         tk.Label(frame, text="Create Prescription", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)

#         patient_ids = []
#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             try:
#                 cursor.execute("SELECT PatientID FROM Patients")
#                 patient_ids = [str(row[0]) for row in cursor.fetchall()]
#             except Exception as e:
#                 messagebox.showerror("Error", f"Failed to fetch patient IDs: {e}")
#             finally:
#                 conn.close()

#         tk.Label(frame, text="Patient ID", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#         self.patient_id = tk.StringVar()
#         if patient_ids:
#             self.patient_id.set(patient_ids[0])
#         else:
#             self.patient_id.set("No Patients Available")
#         patient_id_menu = tk.OptionMenu(frame, self.patient_id, *patient_ids)
#         patient_id_menu.config(font=("Arial", 12), width=27, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#         patient_id_menu.pack(pady=10)

#         tk.Label(frame, text="Medicine Name", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#         self.medicine_name = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#         self.medicine_name.pack(pady=10)

#         tk.Label(frame, text="Dosage", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#         self.dosage = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#         self.dosage.pack(pady=10)

#         tk.Label(frame, text="Frequency", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#         self.frequency = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#         self.frequency.pack(pady=10)

#         tk.Label(frame, text="Duration", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#         self.duration = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#         self.duration.pack(pady=10)

#         self.medicine_list = []
#         tk.Button(frame, text="➕ Add Medicine", command=self.add_medicine, bg="#e67e22", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#d35400").pack(pady=10)
#         tk.Button(frame, text="💾 Save Prescription", command=self.save_prescription, bg="#2ecc71", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#27ae60").pack(pady=10)
#         tk.Button(frame, text="↩️ Back", command=self.create_doctor_dashboard, bg="#3498db", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#2980b9").pack()
#         print("Create prescription screen created.")

#     def add_medicine(self):
#         medicine_name = self.medicine_name.get()
#         dosage = self.dosage.get()
#         frequency = self.frequency.get()
#         duration = self.duration.get()
#         print(f"Adding medicine: {medicine_name}, Dosage={dosage}, Frequency={frequency}, Duration={duration}")

#         if not all([medicine_name, dosage, frequency, duration]):
#             messagebox.showerror("Error", "All medicine fields are required!")
#             return

#         self.medicine_list.append((medicine_name, dosage, frequency, duration))
#         messagebox.showinfo("Success", "Medicine added to list!")
#         self.medicine_name.delete(0, tk.END)
#         self.dosage.delete(0, tk.END)
#         self.frequency.delete(0, tk.END)
#         self.duration.delete(0, tk.END)

#     def save_prescription(self):
#         patient_id = self.patient_id.get()
#         print(f"Saving prescription for PatientID: {patient_id}, Medicines: {self.medicine_list}")
#         if not self.medicine_list or patient_id == "No Patients Available":
#             messagebox.showerror("Error", "Add at least one medicine and select a valid Patient ID!")
#             return

#         conn = connect_db()
#         if not conn:
#             return

#         cursor = conn.cursor()
#         try:
#             cursor.execute(
#                 "INSERT INTO Prescriptions (PatientID, DoctorID, DateIssued, Status) VALUES (?, ?, ?, ?)",
#                 (int(patient_id), self.current_doctor_id, datetime.datetime.now(), "Pending")
#             )
#             cursor.execute("SELECT @@IDENTITY")
#             prescription_id = cursor.fetchone()[0]
#             print(f"Inserted PrescriptionID: {prescription_id}")

#             for medicine in self.medicine_list:
#                 cursor.execute(
#                     "INSERT INTO PrescriptionDetails (PrescriptionID, MedicineName, Dosage, Frequency, Duration) VALUES (?, ?, ?, ?, ?)",
#                     (prescription_id, medicine[0], medicine[1], medicine[2], medicine[3])
#                 )
#             conn.commit()
#             print(f"Inserted {len(self.medicine_list)} medicines for PrescriptionID: {prescription_id}")
#             self.generate_prescription_pdf(prescription_id, patient_id, self.medicine_list)
#             messagebox.showinfo("Success", "Prescription saved and PDF generated!")
#             self.medicine_list.clear()
#             self.create_doctor_dashboard()
#         except pyodbc.Error as e:
#             messagebox.showerror("Error", f"Database error: {e}")
#             print(f"Database error details: {e}")
#         except Exception as e:
#             messagebox.showerror("Error", f"Error: {e}")
#             print(f"General error details: {e}")
#         finally:
#             if conn:
#                 conn.close()

#     def generate_prescription_pdf(self, prescription_id, patient_id, medicines):
#         conn = connect_db()
#         if not conn:
#             return

#         cursor = conn.cursor()
#         try:
#             cursor.execute("SELECT Name FROM Patients WHERE PatientID = ?", (patient_id,))
#             patient_name = cursor.fetchone()[0]
#             print(f"Fetched Patient Name: {patient_name}")
#         except Exception as e:
#             messagebox.showerror("Error", f"Failed to fetch patient name: {e}")
#             return
#         finally:
#             conn.close()

#         try:
#             pdf_file = f"prescription_{prescription_id}.pdf"
#             c = canvas.Canvas(pdf_file, pagesize=letter)
#             c.setFont("Helvetica-Bold", 16)
#             c.drawString(100, 750, "Digital Prescription System")
#             c.setFont("Helvetica", 12)
#             c.drawString(100, 730, f"Prescription ID: {prescription_id}")
#             c.drawString(100, 710, f"Patient: {patient_name}")
#             c.drawString(100, 690, f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
#             y = 660
#             for medicine in medicines:
#                 c.drawString(100, y, f"Medicine: {medicine[0]}, Dosage: {medicine[1]}, Frequency: {medicine[2]}, Duration: {medicine[3]}")
#                 y -= 20
#             c.save()
#             print(f"Generated PDF: {pdf_file}")
#         except Exception as e:
#             messagebox.showerror("Error", f"Failed to generate PDF: {e}")
#             print(f"PDF generation error: {e}")

#     # View Prescriptions with Search
#     def view_prescriptions(self):
#         self.clear_window()
#         frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
#         frame.pack(expand=True, fill="both")

#         tk.Label(frame, text="Prescription History", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=20)
#         tk.Label(frame, text="Search by Patient ID or Date (YYYY-MM-DD)", font=("Arial", 12), bg="#34495e", fg="#ecf0f1").pack()
#         self.search_var = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#         self.search_var.pack(pdy=10)
#         tk.Button(frame, text="🔍 Search", command=self.search_prescriptions, bg="#e67e22", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#d35400").pack(pdy=10)

#         self.tree = ttk.Treeview(frame, columns=("ID", "Patient", "Date", "Status"), show="headings")
#         self.tree.heading("ID", text="Prescription ID")
#         self.tree.heading("Patient", text="Patient Name")
#         self.tree.heading("Date", text="Date Issued")
#         self.tree.heading("Status", text="Status")
#         self.tree.pack(fill="both", expand=True)

#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             try:
#                 if self.current_user_type == "Doctor":
#                     query = """
#                         SELECT p.PrescriptionID, pt.Name, p.DateIssued, p.Status
#                         FROM Prescriptions p
#                         JOIN Patients pt ON p.PatientID = pt.PatientID
#                         WHERE p.DoctorID = ?
#                     """
#                     cursor.execute(query, (self.current_doctor_id,))
#                 elif self.current_user_type == "Patient":
#                     query = """
#                         SELECT p.PrescriptionID, pt.Name, p.DateIssued, p.Status
#                         FROM Prescriptions p
#                         JOIN Patients pt ON p.PatientID = pt.PatientID
#                         JOIN Users u ON pt.UserID = u.UserID
#                         WHERE u.UserID = ?
#                     """
#                     cursor.execute(query, (self.current_user,))
#                 else:
#                     query = """
#                         SELECT p.PrescriptionID, pt.Name, p.DateIssued, p.Status
#                         FROM Prescriptions p
#                         JOIN Patients pt ON p.PatientID = pt.PatientID
#                     """
#                     cursor.execute(query)
#                 for row in cursor.fetchall():
#                     self.tree.insert("", "end", values=(row[0], row[1], row[2].strftime('%Y-%m-%d %H:%M:%S'), row[3]))
#                     print(f"Fetched Prescription: {row}")
#             except Exception as e:
#                 messagebox.showerror("Error", f"Failed to fetch prescriptions: {e}")
#                 print(f"Fetch error: {e}")
#             finally:
#                 conn.close()

#         tk.Button(frame, text="↩️ Back", command=self.create_dashboard, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pdy=10)
#         print("View prescriptions screen created.")

#     def search_prescriptions(self):
#         search_term = self.search_var.get()
#         print(f"Searching prescriptions with term: {search_term}")
#         for item in self.tree.get_children():
#             self.tree.delete(item)

#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             try:
#                 if search_term.isdigit():
#                     query = """
#                         SELECT p.PrescriptionID, pt.Name, p.DateIssued, p.Status
#                         FROM Prescriptions p
#                         JOIN Patients pt ON p.PatientID = pt.PatientID
#                         WHERE p.PrescriptionID = ? OR pt.PatientID = ?
#                     """
#                     cursor.execute(query, (int(search_term), int(search_term)))
#                 else:
#                     try:
#                         datetime.datetime.strptime(search_term, '%Y-%m-%d')
#                         query = """
#                             SELECT p.PrescriptionID, pt.Name, p.DateIssued, p.Status
#                             FROM Prescriptions p
#                             JOIN Patients pt ON p.PatientID = pt.PatientID
#                             WHERE CONVERT(date, p.DateIssued) = ?
#                         """
#                         cursor.execute(query, (search_term,))
#                     except ValueError:
#                         messagebox.showerror("Error", "Invalid date format! Use YYYY-MM-DD.")
#                         return
#                 for row in cursor.fetchall():
#                     self.tree.insert("", "end", values=(row[0], row[1], row[2].strftime('%Y-%m-%d %H:%M:%S'), row[3]))
#                     print(f"Search Result: {row}")
#             except Exception as e:
#                 messagebox.showerror("Error", f"Search failed: {e}")
#                 print(f"Search error: {e}")
#             finally:
#                 conn.close()

#     # Patient Dashboard
#     def create_patient_dashboard(self):
#         self.clear_window()
#         frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
#         frame.pack(expand=True, fill="both")

#         tk.Label(frame, text="Patient Dashboard", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pdy=20)
#         tk.Button(frame, text="📋 View Prescriptions", command=self.view_prescriptions, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pdy=10)
#         tk.Button(frame, text="🚪 Logout", command=self.create_login_screen, bg="#e74c3c", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#c0392b").pack(pdy=10)
#         print("Patient dashboard created.")

#     # Pharmacist Dashboard
#     def create_pharmacist_dashboard(self):
#         self.clear_window()
#         frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
#         frame.pack(expand=True, fill="both")

#         tk.Label(frame, text="Pharmacist Dashboard", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pdy=20)
#         tk.Label(frame, text="Prescription ID to Verify", font=("Arial", 14), bg="#34495e", fg="#ecf0f1").pack()
#         self.verify_prescription_id = tk.Entry(frame, font=("Arial", 12), width=30, bd=2, relief="solid", bg="#ecf0f1", fg="#2c3e50")
#         self.verify_prescription_id.pack(pdy=10)
#         tk.Button(frame, text="✅ Mark as Dispensed", command=self.mark_dispensed, bg="#2ecc71", fg="white", font=("Arial", 14, "bold"), width=20, bd=0, activebackground="#27ae60").pack(pdy=10)
#         tk.Button(frame, text="📋 View Prescriptions", command=self.view_prescriptions, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pdy=10)
#         tk.Button(frame, text="🚪 Logout", command=self.create_login_screen, bg="#e74c3c", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#c0392b").pack(pdy=10)
#         print("Pharmacist dashboard created.")

#     def mark_dispensed(self):
#         prescription_id = self.verify_prescription_id.get()
#         print(f"Marking prescription as dispensed: ID={prescription_id}")
#         if not prescription_id:
#             messagebox.showerror("Error", "Please enter a Prescription ID!")
#             return

#         conn = connect_db()
#         if not conn:
#             return

#         cursor = conn.cursor()
#         try:
#             cursor.execute("UPDATE Prescriptions SET Status = 'Dispensed' WHERE PrescriptionID = ?", (int(prescription_id),))
#             if cursor.rowcount == 0:
#                 messagebox.showerror("Error", "Prescription ID not found!")
#             else:
#                 conn.commit()
#                 print(f"Marked PrescriptionID {prescription_id} as Dispensed")
#                 messagebox.showinfo("Success", "Prescription marked as dispensed!")
#             self.create_pharmacist_dashboard()
#         except Exception as e:
#             messagebox.showerror("Error", f"Failed to update prescription: {e}")
#             print(f"Update error: {e}")
#         finally:
#             if conn:
#                 conn.close()

#     # Admin Dashboard
#     def create_admin_dashboard(self):
#         self.clear_window()
#         frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
#         frame.pack(expand=True, fill="both")

#         tk.Label(frame, text="Admin Dashboard", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pdy=20)
#         tk.Button(frame, text="📊 View Analytics", command=self.view_analytics, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pdy=10)
#         tk.Button(frame, text="🚪 Logout", command=self.create_login_screen, bg="#e74c3c", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#c0392b").pack(pdy=10)
#         print("Admin dashboard created.")

#     # Analytics
#     def view_analytics(self):
#         self.clear_window()
#         frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=20, bd=2, relief="ridge")
#         frame.pack(expand=True, fill="both")

#         tk.Label(frame, text="Prescription Analytics", font=("Arial", 28, "bold"), bg="#34495e", fg="#ecf0f1").pack(pdy=20)

#         conn = connect_db()
#         if conn:
#             cursor = conn.cursor()
#             try:
#                 cursor.execute("""
#                     SELECT d.Name, COUNT(p.PrescriptionID) as PrescriptionCount
#                     FROM Doctors d
#                     LEFT JOIN Prescriptions p ON d.DoctorID = p.DoctorID
#                     GROUP BY d.Name
#                 """)
#                 data = cursor.fetchall()
#                 doctors = [row[0] for row in data if row[0]]
#                 counts = [row[1] for row in data if row[0]]

#                 fig, ax = plt.subplots(figsize=(6, 4))
#                 ax.bar(doctors, counts, color="#3498db")
#                 ax.set_xlabel("Doctors")
#                 ax.set_ylabel("Number of Prescriptions")
#                 ax.set_title("Prescriptions Issued by Doctor")
#                 ax.tick_params(axis='x', rotation=45)

#                 canvas = FigureCanvasTkAgg(fig, master=frame)
#                 canvas.draw()
#                 canvas.get_tk_widget().pack(fill="both", expand=True)
#                 print(f"Generated Analytics for Doctors: {doctors}, Counts: {counts}")
#             except Exception as e:
#                 messagebox.showerror("Error", f"Failed to generate analytics: {e}")
#                 print(f"Analytics error: {e}")
#             finally:
#                 conn.close()

#         tk.Button(frame, text="↩️ Back", command=self.create_admin_dashboard, bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=20, bd=0, activebackground="#2980b9").pack(pdy=10)
#         print("Analytics screen created.")

# # Run Application
# if __name__ == "__main__":
#     print("Starting application...")
#     root = tk.Tk()
#     app = PrescriptionApp(root)
#     root.mainloop()
#     print("Application closed.")