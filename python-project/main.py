from tkinter import *
from database import Database

db = Database()

root = Tk()
root.title("Student Management System")
root.geometry("550x420")

Label(
    root,
    text="Student Management System",
    font=("Arial", 16, "bold"),
    bg="cyan"
).pack(fill=X)

frame = Frame(root, padx=20, pady=20)
frame.pack(pady=30)

roll_var = StringVar()
name_var = StringVar()
degree_var = StringVar()
gpa_var = StringVar()
status = StringVar()

# ---------- FORM ----------
Label(frame, text="Roll No").grid(row=0, column=0, sticky=W)
Entry(frame, textvariable=roll_var).grid(row=0, column=1)

Label(frame, text="Name").grid(row=1, column=0, sticky=W)
Entry(frame, textvariable=name_var).grid(row=1, column=1)

Label(frame, text="Degree").grid(row=2, column=0, sticky=W)
Entry(frame, textvariable=degree_var).grid(row=2, column=1)

Label(frame, text="GPA (0–10)").grid(row=3, column=0, sticky=W)
Entry(frame, textvariable=gpa_var).grid(row=3, column=1)

# ---------- COMMON VALIDATION ----------
def validate_inputs():
    if roll_var.get() == "" or name_var.get() == "" or degree_var.get() == "" or gpa_var.get() == "":
        status.set("All fields are required ❌")
        return False

    try:
        gpa = float(gpa_var.get())
        if gpa < 0 or gpa > 10:
            status.set("GPA must be between 0 and 10 ❌")
            return False
    except:
        status.set("GPA must be a number ❌")
        return False

    return True

# ---------- BUTTON FUNCTIONS ----------
def add_student():
    if not validate_inputs():
        return
    try:
        db.insert_student(
            int(roll_var.get()),
            name_var.get(),
            degree_var.get(),
            float(gpa_var.get())
        )
        status.set("Student added successfully ✅")
    except:
        status.set("Student already exists ❌")

def select_operation():
    if roll_var.get() == "":
        status.set("Enter Roll No ❌")
        return

    data = db.select_student(int(roll_var.get()))
    if data:
        _, name, degree, gpa = data
        name_var.set(name)
        degree_var.set(degree)
        gpa_var.set(gpa)
        status.set("Record fetched successfully ✅")
    else:
        status.set("Record not found ❌")

def update_operation():
    if not validate_inputs():
        return

    success = db.update_student(
        int(roll_var.get()),
        name_var.get(),
        degree_var.get(),
        float(gpa_var.get()),
        updated_by="Admin"
    )

    if success:
        status.set("Record updated successfully ✅")
    else:
        status.set("Update failed ❌ Select record first")

def delete_student():
    if roll_var.get() == "":
        status.set("Enter Roll No ❌")
        return

    db.delete_student(int(roll_var.get()))
    clear_fields()
    status.set("Record deleted successfully ✅")

def clear_fields():
    roll_var.set("")
    name_var.set("")
    degree_var.set("")
    gpa_var.set("")
    status.set("Cleared")

# ---------- BUTTONS ----------
Button(frame, text="Add Student", width=15, command=add_student)\
    .grid(row=4, column=0, pady=10)

Button(frame, text="Select Operation", width=15, command=select_operation)\
    .grid(row=4, column=1, pady=10)

Button(frame, text="Update Details", width=15, command=update_operation)\
    .grid(row=5, column=0, pady=10)

Button(frame, text="Delete Student", width=15, command=delete_student)\
    .grid(row=5, column=1, pady=10)

Button(frame, text="Clear", width=32, command=clear_fields)\
    .grid(row=6, column=0, columnspan=2, pady=10)

Label(root, textvariable=status, fg="green").pack()

root.mainloop()
