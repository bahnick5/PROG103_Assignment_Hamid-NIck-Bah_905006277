import tkinter as tk
from tkinter import messagebox

# =======================
# CONSTANTS
# =======================
GRADE_POINTS = {
    "A": 4,
    "B": 3,
    "C": 2,
    "D": 1,
    "F": 0
}

records = []

# =======================
# VALIDATION
# =======================
def validate_inputs():
    fields = [
        student_id.get(),
        name.get(),
        department.get(),
        course.get(),
        credit.get(),
        grade.get()
    ]

    for value in fields:
        if value.strip() == "":
            messagebox.showerror("Error", "All fields are required.")
            return False

    if grade.get().upper() not in GRADE_POINTS:
        messagebox.showerror("Error", "Grade must be A-F")
        return False

    return True


# =======================
# REGISTER STUDENT
# =======================
def register_student():
    if not validate_inputs():
        return

    try:
        credit_value = int(credit.get())
    except ValueError:
        messagebox.showerror("Error", "Credit Unit must be a whole number.")
        return

    record = {
        "id": student_id.get(),
        "name": name.get(),
        "dept": department.get(),
        "course": course.get(),
        "credit": credit_value,
        "grade": grade.get().upper()
    }

    records.append(record)

    output.delete("1.0", tk.END)
    output.insert(tk.END, "Student Registered Successfully\n")


# =======================
# GPA CALCULATION
# =======================
def calculate_gpa():
    if len(records) == 0:
        messagebox.showwarning("Empty", "No records available.")
        return

    sid = student_id.get().strip()

    if sid == "":
        messagebox.showerror("Error", "Enter a Student ID to calculate GPA.")
        return

    student_records = [r for r in records if r["id"] == sid]

    if len(student_records) == 0:
        messagebox.showinfo("Not Found", "No records found for this Student ID.")
        return

    total_points = 0
    total_units = 0

    for r in student_records:
        gp = GRADE_POINTS[r["grade"]]
        total_points += gp * r["credit"]
        total_units += r["credit"]

    gpa = total_points / total_units
    latest = student_records[-1]

    result = (
        "\nSTUDENT RESULT\n"
        "-------------------\n"
        f"ID: {latest['id']}\n"
        f"Name: {latest['name']}\n"
        f"Department: {latest['dept']}\n"
        f"Courses Registered: {len(student_records)}\n"
        f"Total Credit Units: {total_units}\n"
        f"GPA: {gpa:.2f}"
    )

    output.delete("1.0", tk.END)
    output.insert(tk.END, result)


# =======================
# SEARCH
# =======================
def search_record():
    sid = student_id.get().strip()

    for student in records:
        if student["id"] == sid:
            output.delete("1.0", tk.END)

            output.insert(
                tk.END,
                f"""
FOUND

Name:
{student['name']}

Department:
{student['dept']}

Course:
{student['course']}
"""
            )
            return

    messagebox.showinfo("Search", "Student not found")


# =======================
# CLEAR FIELDS
# =======================
def clear_fields():
    fields_to_clear = [
        student_id,
        name,
        department,
        course,
        credit,
        grade
    ]

    for box in fields_to_clear:
        box.delete(0, tk.END)

    output.delete("1.0", tk.END)


# =======================
# EXIT APP
# =======================
def exit_program():
    root.destroy()


# =======================
# GUI SETUP
# =======================
root = tk.Tk()
root.title("Smart Student Academic Portal")
root.geometry("650x650")

# INPUT FIELDS
student_id = tk.Entry(root)
name = tk.Entry(root)
department = tk.Entry(root)
course = tk.Entry(root)
credit = tk.Entry(root)
grade = tk.Entry(root)

labels = [
    "Student ID",
    "Full Name",
    "Department",
    "Course",
    "Credit Unit",
    "Grade"
]

entries = [
    student_id,
    name,
    department,
    course,
    credit,
    grade
]

# LAYOUT
for i in range(len(labels)):
    tk.Label(root, text=labels[i]).grid(row=i, column=0, padx=10, pady=8)
    entries[i].grid(row=i, column=1)

# BUTTONS
tk.Button(root, text="Register", command=register_student).grid(row=7, column=0)
tk.Button(root, text="Calculate GPA", command=calculate_gpa).grid(row=7, column=1)
tk.Button(root, text="Search", command=search_record).grid(row=8, column=0)
tk.Button(root, text="Clear", command=clear_fields).grid(row=8, column=1)
tk.Button(root, text="Exit", command=exit_program).grid(row=9, column=0)

# OUTPUT BOX
output = tk.Text(root, height=15, width=60)
output.grid(row=10, columnspan=2, padx=10, pady=20)

root.mainloop()