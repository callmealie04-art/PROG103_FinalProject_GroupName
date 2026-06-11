import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
import random

# ========== BACKEND LOGIC (Structured Programming) ==========

patients = []
next_id = 1
completed_patients = []

# Function 1: Add patient logic
def add_patient_logic(name, age, symptoms, priority):
    global next_id
    # Input validation
    if not name or not age or not symptoms:
        return False, "All fields required"
    try:
        age = int(age)
        if age < 0 or age > 150:
            return False, "Age must be between 0 and 150"
    except:
        return False, "Age must be a number"
    
    # Create patient dictionary
    patient = {
        "id": next_id,
        "name": name,
        "age": age,
        "symptoms": symptoms,
        "priority": priority,
        "arrival_time": datetime.now(),
        "status": "Waiting"
    }
    patients.append(patient)
    next_id += 1
    return True, f"✅ Patient {name} added. Queue position: {len(patients)}"

# Function 2: Process next patient logic
def process_next_patient_logic():
    if not patients:
        return None, "No patients in queue"
    
    # Sort: Emergency first, then by arrival time
    emergency = [p for p in patients if p["priority"] == "Emergency"]
    normal = [p for p in patients if p["priority"] == "Normal"]
    emergency.sort(key=lambda x: x["arrival_time"])
    normal.sort(key=lambda x: x["arrival_time"])
    sorted_queue = emergency + normal
    
    next_patient = sorted_queue[0]
    patients.remove(next_patient)
    next_patient["status"] = "Completed"
    completed_patients.append(next_patient)
    
    return next_patient, f"🩺 Now processing: {next_patient['name']} (ID: {next_patient['id']})"

# Function 3: Get queue display
def get_queue_display():
    if not patients:
        return "📋 Queue is empty\n"
    
    # Sort queue
    emergency = [p for p in patients if p["priority"] == "Emergency"]
    normal = [p for p in patients if p["priority"] == "Normal"]
    emergency.sort(key=lambda x: x["arrival_time"])
    normal.sort(key=lambda x: x["arrival_time"])
    sorted_queue = emergency + normal
    
    output = "=" * 50 + "\n"
    output += "📋 CURRENT QUEUE\n"
    output += "=" * 50 + "\n"
    output += f"{'Pos':<4} {'ID':<5} {'Name':<15} {'Age':<5} {'Priority':<10} {'Symptoms'}\n"
    output += "-" * 50 + "\n"
    
    for idx, p in enumerate(sorted_queue, 1):
        output += f"{idx:<4} {p['id']:<5} {p['name']:<15} {p['age']:<5} {p['priority']:<10} {p['symptoms']}\n"
    
    output += "=" * 50 + "\n"
    output += f"Total waiting: {len(patients)} patients\n"
    return output

# Function 4: Get statistics
def get_statistics():
    if not completed_patients and not patients:
        return "No data available"
    
    total_emergency = len([p for p in completed_patients if p["priority"] == "Emergency"])
    total_normal = len([p for p in completed_patients if p["priority"] == "Normal"])
    waiting_emergency = len([p for p in patients if p["priority"] == "Emergency"])
    waiting_normal = len([p for p in patients if p["priority"] == "Normal"])
    
    output = "=" * 50 + "\n"
    output += "📊 CLINIC STATISTICS\n"
    output += "=" * 50 + "\n"
    output += f"✅ Completed patients: {len(completed_patients)}\n"
    output += f"   - Emergency: {total_emergency}\n"
    output += f"   - Normal: {total_normal}\n"
    output += f"\n⏳ Waiting patients: {len(patients)}\n"
    output += f"   - Emergency: {waiting_emergency}\n"
    output += f"   - Normal: {waiting_normal}\n"
    output += "=" * 50
    return output

# Function 5: Search patient by ID
def search_patient_by_id(patient_id):
    try:
        patient_id = int(patient_id)
    except:
        return None, "Invalid ID. Must be a number."
    
    # Search in waiting patients
    for p in patients:
        if p["id"] == patient_id:
            return p, f"Found in waiting queue: {p['name']} (Priority: {p['priority']})"
    
    # Search in completed patients
    for p in completed_patients:
        if p["id"] == patient_id:
            return p, f"Found in completed records: {p['name']} (Priority: {p['priority']})"
    
    return None, f"No patient found with ID: {patient_id}"

# Function 6: Clear all data
def clear_all_data():
    global patients, next_id, completed_patients
    patients = []
    completed_patients = []
    next_id = 1
    return True, "All data cleared successfully!"


# ========== GUI CLASS ==========

class ClinicQueueApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🏥 Sierra Leone Clinic Queue Management System")
        self.root.geometry("900x700")
        self.root.configure(bg="#f0f0f0")
        
        # Title
        title_frame = tk.Frame(root, bg="#2c3e50", height=80)
        title_frame.pack(fill="x")
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="🏥 SIERRA LEONE CLINIC QUEUE SYSTEM", 
                 font=("Arial", 18, "bold"), fg="white", bg="#2c3e50").pack(pady=25)
        
        # Main container
        main_container = tk.Frame(root, bg="#f0f0f0")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Left Panel - Input Form
        left_panel = tk.Frame(main_container, bg="white", relief="ridge", bd=2)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        tk.Label(left_panel, text="📝 PATIENT REGISTRATION", font=("Arial", 14, "bold"), 
                 bg="white", fg="#2c3e50").pack(pady=15)
        
        form_frame = tk.Frame(left_panel, bg="white")
        form_frame.pack(padx=20, pady=10)
        
        # Name
        tk.Label(form_frame, text="Full Name:", font=("Arial", 11), bg="white").grid(row=0, column=0, sticky="w", pady=8)
        self.name_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
        self.name_entry.grid(row=0, column=1, pady=8, padx=10)
        
        # Age
        tk.Label(form_frame, text="Age:", font=("Arial", 11), bg="white").grid(row=1, column=0, sticky="w", pady=8)
        self.age_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
        self.age_entry.grid(row=1, column=1, pady=8, padx=10)
        
        # Symptoms
        tk.Label(form_frame, text="Symptoms:", font=("Arial", 11), bg="white").grid(row=2, column=0, sticky="w", pady=8)
        self.symptoms_entry = tk.Entry(form_frame, font=("Arial", 11), width=25)
        self.symptoms_entry.grid(row=2, column=1, pady=8, padx=10)
        
        # Priority
        tk.Label(form_frame, text="Priority:", font=("Arial", 11), bg="white").grid(row=3, column=0, sticky="w", pady=8)
        self.priority_var = tk.StringVar(value="Normal")
        priority_frame = tk.Frame(form_frame, bg="white")
        priority_frame.grid(row=3, column=1, sticky="w")
        tk.Radiobutton(priority_frame, text="🔴 Emergency", variable=self.priority_var, 
                       value="Emergency", bg="white", fg="red", font=("Arial", 10)).pack(side="left")
        tk.Radiobutton(priority_frame, text="🟢 Normal", variable=self.priority_var, 
                       value="Normal", bg="white", fg="green", font=("Arial", 10)).pack(side="left", padx=10)
        
        # Buttons
        button_frame = tk.Frame(left_panel, bg="white")
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="➕ Add Patient", command=self.add_patient_gui,
                  bg="#27ae60", fg="white", font=("Arial", 11, "bold"), width=18, height=2).pack(pady=5)
        tk.Button(button_frame, text="🧹 Clear Fields", command=self.clear_fields,
                  bg="#f39c12", fg="white", font=("Arial", 11, "bold"), width=18, height=2).pack(pady=5)
        
        # Right Panel - Actions
        right_panel = tk.Frame(main_container, bg="#ecf0f1", relief="ridge", bd=2)
        right_panel.pack(side="right", fill="both", expand=True)
        
        tk.Label(right_panel, text="⚡ QUEUE ACTIONS", font=("Arial", 14, "bold"), 
                 bg="#ecf0f1", fg="#2c3e50").pack(pady=15)
        
        action_frame = tk.Frame(right_panel, bg="#ecf0f1")
        action_frame.pack(pady=10)
        
        tk.Button(action_frame, text="▶ Process Next Patient", command=self.process_next_gui,
                  bg="#2980b9", fg="white", font=("Arial", 11, "bold"), width=20, height=2).pack(pady=5)
        tk.Button(action_frame, text="📋 Show Queue", command=self.show_queue_gui,
                  bg="#8e44ad", fg="white", font=("Arial", 11, "bold"), width=20, height=2).pack(pady=5)
        tk.Button(action_frame, text="📊 View Statistics", command=self.show_statistics_gui,
                  bg="#16a085", fg="white", font=("Arial", 11, "bold"), width=20, height=2).pack(pady=5)
        tk.Button(action_frame, text="🔍 Search Patient", command=self.search_patient_gui,
                  bg="#e67e22", fg="white", font=("Arial", 11, "bold"), width=20, height=2).pack(pady=5)
        tk.Button(action_frame, text="🗑 Clear All Data", command=self.clear_all_gui,
                  bg="#c0392b", fg="white", font=("Arial", 11, "bold"), width=20, height=2).pack(pady=5)
        tk.Button(action_frame, text="🚪 Exit System", command=self.exit_app,
                  bg="#7f8c8d", fg="white", font=("Arial", 11, "bold"), width=20, height=2).pack(pady=5)
        
        # Output Area - Bottom
        output_frame = tk.Frame(root, bg="#2c3e50")
        output_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        tk.Label(output_frame, text="📟 SYSTEM OUTPUT", font=("Arial", 12, "bold"), 
                 fg="white", bg="#2c3e50").pack(anchor="w", pady=5)
        
        self.output_area = tk.Text(output_frame, height=12, font=("Consolas", 10), 
                                   bg="#2c3e50", fg="#ecf0f1", insertbackground="white")
        self.output_area.pack(fill="both", expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(self.output_area)
        scrollbar.pack(side="right", fill="y")
        self.output_area.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.output_area.yview)
        
        # Status Bar
        self.status_var = tk.StringVar()
        self.status_var.set("✅ System Ready | SDG 3 & 9: Healthcare Innovation")
        status_bar = tk.Label(root, textvariable=self.status_var, bd=1, relief=tk.SUNKEN, 
                              anchor=tk.W, font=("Arial", 9), bg="#34495e", fg="white")
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Welcome message
        self.output_area.insert(tk.END, "=" * 60 + "\n")
        self.output_area.insert(tk.END, "🏥 WELCOME TO SIERRA LEONE CLINIC QUEUE SYSTEM\n")
        self.output_area.insert(tk.END, "=" * 60 + "\n")
        self.output_area.insert(tk.END, "✅ SDG 3: Good Health and Well-being\n")
        self.output_area.insert(tk.END, "✅ SDG 9: Industry, Innovation and Infrastructure\n")
        self.output_area.insert(tk.END, "-" * 60 + "\n")
        self.output_area.insert(tk.END, "Ready to register patients. Use the form on the left.\n\n")
    
    # GUI Functions
    def add_patient_gui(self):
        name = self.name_entry.get().strip()
        age = self.age_entry.get().strip()
        symptoms = self.symptoms_entry.get().strip()
        priority = self.priority_var.get()
        
        success, msg = add_patient_logic(name, age, symptoms, priority)
        if success:
            self.status_var.set(msg)
            self.clear_fields()
            self.output_area.insert(tk.END, f"✅ {msg}\n")
            self.output_area.see(tk.END)
            messagebox.showinfo("Success", msg)
        else:
            self.status_var.set(f"❌ Error: {msg}")
            messagebox.showerror("Error", msg)
    
    def process_next_gui(self):
        patient, msg = process_next_patient_logic()
        if patient:
            self.output_area.insert(tk.END, f"\n🩺 {msg}\n")
            self.output_area.insert(tk.END, f"   ├─ Age: {patient['age']}\n")
            self.output_area.insert(tk.END, f"   ├─ Priority: {patient['priority']}\n")
            self.output_area.insert(tk.END, f"   └─ Symptoms: {patient['symptoms']}\n\n")
            self.output_area.see(tk.END)
            self.status_var.set(f"🩺 Processed: {patient['name']}")
            messagebox.showinfo("Processing", msg)
        else:
            self.status_var.set("⚠️ Queue empty")
            messagebox.showwarning("No Patients", msg)
    
    def show_queue_gui(self):
        display = get_queue_display()
        self.output_area.insert(tk.END, display + "\n")
        self.output_area.see(tk.END)
        self.status_var.set("📋 Queue displayed")
    
    def show_statistics_gui(self):
        stats = get_statistics()
        self.output_area.insert(tk.END, stats + "\n\n")
        self.output_area.see(tk.END)
        self.status_var.set("📊 Statistics displayed")
    
    def search_patient_gui(self):
        # Create search dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("🔍 Search Patient")
        dialog.geometry("400x200")
        dialog.configure(bg="#ecf0f1")
        dialog.transient(self.root)
        dialog.grab_set()
        
        tk.Label(dialog, text="Enter Patient ID:", font=("Arial", 12), bg="#ecf0f1").pack(pady=20)
        id_entry = tk.Entry(dialog, font=("Arial", 12), width=20)
        id_entry.pack(pady=10)
        
        def do_search():
            patient_id = id_entry.get()
            patient, msg = search_patient_by_id(patient_id)
            if patient:
                self.output_area.insert(tk.END, f"\n🔍 {msg}\n")
                self.output_area.insert(tk.END, f"   ├─ Age: {patient['age']}\n")
                self.output_area.insert(tk.END, f"   ├─ Symptoms: {patient['symptoms']}\n")
                self.output_area.insert(tk.END, f"   ├─ Priority: {patient['priority']}\n")
                self.output_area.insert(tk.END, f"   └─ Status: {patient['status']}\n\n")
                messagebox.showinfo("Patient Found", msg)
            else:
                messagebox.showerror("Not Found", msg)
            dialog.destroy()
        
        tk.Button(dialog, text="Search", command=do_search, bg="#2980b9", fg="white",
                  font=("Arial", 10, "bold"), width=15).pack(pady=10)
    
    def clear_all_gui(self):
        if messagebox.askyesno("Confirm Clear", "⚠️ WARNING: This will delete ALL patient data!\n\nAre you sure?"):
            success, msg = clear_all_data()
            self.output_area.insert(tk.END, f"🗑 {msg}\n")
            self.output_area.see(tk.END)
            self.status_var.set("🗑 All data cleared")
            messagebox.showinfo("Cleared", msg)
    
    def clear_fields(self):
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.symptoms_entry.delete(0, tk.END)
        self.priority_var.set("Normal")
        self.status_var.set("🧹 Fields cleared")
    
    def exit_app(self):
        if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
            self.root.destroy()


# ========== MAIN ==========
if __name__ == "__main__":
    root = tk.Tk()
    app = ClinicQueueApp(root)
    root.mainloop()