import customtkinter as ctk
from tkinter import messagebox, ttk
import pyodbc
from datetime import datetime

# Step 1: Database Handler Class
class DatabaseHandler:
    def _init_(self):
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
    def _init_(self, root):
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
    def _init_(self, app):
        self.app = app
        self.frame = ctk.CTkFrame(self.app.root, fg_color="#D6D0D4")  # Changed to aqua background
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Digital Prescription System",
            font=("jokerman", 40, "bold"),
            text_color="#2B2D42"
        ).pack(pady=30)

        ctk.CTkLabel(self.frame, text="Username:", font=("Roboto", 14)).pack(pady=8)
        self.username_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14 ))  # Increased width
        self.username_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Password:", font=("Roboto", 14)).pack(pady=8)
        self.password_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14 ), show="*")  # Increased width
        self.password_entry.pack(pady=5)

        ctk.CTkButton(
            self.frame,
            text="Login",
            fg_color="#060D11",
            hover_color="#2980B9",
            font=("Roboto", 14, "bold"),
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
    def _init_(self, app):
        self.app = app
        self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")  # Changed to aqua background
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Welcome, Doctor!",
            font=("Roboto", 40, "bold"),
            text_color="#0D0E0F"
        ).pack(pady=30)

        ctk.CTkButton(
            self.frame,
            text="Add Patient",
            fg_color="#060607",
            hover_color="#6994E4",
            font=("Roboto", 30, "bold"),
            command=self.app.show_add_patient
        ).pack(pady=20)
        ctk.CTkButton(
            self.frame,
            text="Add Prescription",
            fg_color="#090B0C",
            hover_color="#79C2EC",
            font=("Roboto",30, "bold"),
            command=self.app.show_add_prescription
        ).pack(pady=20)
        ctk.CTkButton(
            self.frame,
            text="View Patients",
            fg_color="#0F1013",
            hover_color="#7CB6E2",
            font=("Roboto", 30, "bold"),
            command=self.app.show_view_patients
        ).pack(pady=20)
        ctk.CTkButton(
            self.frame,
            text="View Prescriptions",
            fg_color="#0B0D0E",
            hover_color="#8DC8F0",
            font=("Roboto", 30, "bold"),
            command=self.app.show_view_prescriptions
        ).pack(pady=20)
        ctk.CTkButton(
            self.frame,
            text="Logout",
            fg_color="#E74C3C",
            hover_color="#C0392B",
            font=("Roboto", 30, "bold"),
            command=self.app.show_login_screen
        ).pack(pady=20)

# Step 5: Add Patient Screen Class
class AddPatientScreen:
    def _init_(self, app):
        self.app = app
        self.frame = ctk.CTkFrame(self.app.root, fg_color="#ABC6D4")  # Changed to aqua background
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Add New Patient",
            font=("Roboto", 40, "bold"),
            text_color="#2B2D42"
        ).pack(pady=20)

        ctk.CTkLabel(self.frame, text="Name:", font=("Roboto", 14)).pack(pady=5)
        self.name_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
        self.name_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Age:", font=("Roboto", 14)).pack(pady=5)
        self.age_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
        self.age_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Gender:", font=("Roboto", 14)).pack(pady=5)
        self.gender_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
        self.gender_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Contact:", font=("Roboto", 14)).pack(pady=5)
        self.contact_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
        self.contact_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Medical History:", font=("Roboto", 14)).pack(pady=5)
        self.history_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))  # Increased size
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
    def _init_(self, app):
        self.app = app
        self.frame = ctk.CTkFrame(self.app.root, fg_color="#A3D8F4")  # Changed to aqua background
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Add Prescription",
            font=("Roboto", 20, "bold"),
            text_color="#2B2D42"
        ).pack(pady=20)

        ctk.CTkLabel(self.frame, text="Patient ID:", font=("book antique", 14)).pack(pady=5)
        self.patient_id_entry = ctk.CTkEntry(self.frame, width=350, font=("Roboto", 14))  # Increased width
        self.patient_id_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Medicines (e.g., Paracetamol, 500mg, 2x daily, 5 days):", font=("Roboto", 14)).pack(pady=5)
        self.medicines_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))  # Increased size
        self.medicines_entry.pack(pady=5)

        ctk.CTkLabel(self.frame, text="Instructions:", font=("Roboto", 14)).pack(pady=5)
        self.instructions_entry = ctk.CTkTextbox(self.frame, width=350, height=120, font=("Roboto", 14))  # Increased size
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
    def _init_(self, app):
        self.app = app
        self.frame = ctk.CTkFrame(self.app.root, fg_color="#93D1F3")  # Changed to aqua background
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
        self.tree.column("Name", width=50)
        self.tree.column("Age", width=50)
        self.tree.column("Gender", width=80)
        self.tree.column("Contact", width=50)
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
    def _init_(self, app):
        self.app = app
        self.frame = ctk.CTkFrame(self.app.root, fg_color="#80C8F1")  # Changed to aqua background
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
        self.tree.column("ID", width=40)
        self.tree.column("Date", width=40)
        self.tree.column("Patient", width=40)
        self.tree.column("Medicines", width=40)
        self.tree.column("Instructions", width=100)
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
if __name__ == "_main_":
    root = ctk.CTk()
    app = PrescriptionApp(root)
    root.mainloop()