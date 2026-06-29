from tkinter import *
from tkinter import ttk, messagebox

# Main Window
root = Tk()
root.title("HSC Result Calculator")
root.geometry("900x700")
root.configure(bg="#e8f1f8")
root.resizable(False, False)

# Fonts
title_font = ("Segoe UI", 22, "bold")
label_font = ("Segoe UI", 11, "bold")
entry_font = ("Segoe UI", 11)

# Header
header = Frame(root, bg="#1e3d59", height=80)
header.pack(fill=X)

Label(header, text="HSC Result Calculator",
      bg="#1e3d59", fg="white",
      font=title_font).pack(pady=20)

main_frame = Frame(root, bg="#e8f1f8")
main_frame.pack(pady=20)

# Student Information
info_frame = LabelFrame(main_frame, text="Student Information",
                        font=label_font, bg="#e8f1f8", padx=20, pady=15)
info_frame.grid(row=0, column=0, padx=20, pady=10)

Label(info_frame, text="Student Name", bg="#e8f1f8", font=label_font).grid(row=0, column=0)
entry_name = Entry(info_frame, font=entry_font, width=30)
entry_name.grid(row=0, column=1, padx=10, pady=5)

Label(info_frame, text="Seat Number", bg="#e8f1f8", font=label_font).grid(row=1, column=0)
entry_seat = Entry(info_frame, font=entry_font, width=30)
entry_seat.grid(row=1, column=1, padx=10, pady=5)

Label(info_frame, text="College Name", bg="#e8f1f8", font=label_font).grid(row=2, column=0)
entry_college = Entry(info_frame, font=entry_font, width=30)
entry_college.grid(row=2, column=1, padx=10, pady=5)

# Students Marks
marks_frame = LabelFrame(main_frame, text="Enter Subject Marks (Out of 100)",
                         font=label_font, bg="#e8f1f8", padx=20, pady=15)
marks_frame.grid(row=1, column=0, padx=20, pady=10)

subjects = ["Physics", "Chemistry", "Mathematics",
            "English", "Geography", "Sanskrit"]

entries = {}

# Input Fields
row_no = 0
for sub in subjects:
    Label(marks_frame, text=sub, bg="#e8f1f8", font=label_font).grid(row=row_no, column=0)
    
    e = Entry(marks_frame, font=entry_font, width=10)
    e.grid(row=row_no, column=1, padx=10, pady=5)
    
    entries[sub] = e
    row_no += 1

# Result Calculation
def generate_result():
    name = entry_name.get()
    seat = entry_seat.get()
    college = entry_college.get()

    marks = {}
    total = 0
    passed = True
    fail_subjects = []

    # Check marks input fields
    for sub in subjects:
        value = entries[sub].get()

        # Check empty
        if value == "":
            messagebox.showerror("Error", "Please fill all marks")
            return

        try:
            mark = int(value)
        except:
            messagebox.showerror("Error", "Enter valid numbers only")
            return

        if mark < 0 or mark > 100:
            messagebox.showerror("Error", "Marks must be between 0 and 100")
            return

        marks[sub] = mark
        total = total + mark

        
        if mark < 35:
            passed = False
            fail_subjects.append(sub)

    percentage = round((total / 600) * 100, 2)

    # Result Window
    result_win = Toplevel(root)
    result_win.title("Result Sheet")
    result_win.geometry("800x650")
    result_win.configure(bg="#f4f9ff")

    Label(result_win, text="HSC RESULT SHEET",
          font=("Segoe UI", 20, "bold"),
          bg="#2c7be5", fg="white").pack(fill=X)

    info = Frame(result_win, bg="#f4f9ff")
    info.pack(pady=15)

    Label(info, text="Name : " + name, bg="#f4f9ff", font=label_font).grid(row=0, column=0, padx=20)
    Label(info, text="Seat No : " + seat, bg="#f4f9ff", font=label_font).grid(row=0, column=1, padx=20)
    Label(info, text="College : " + college, bg="#f4f9ff", font=label_font).grid(row=1, column=0, columnspan=2)

    table = Frame(result_win, bg="#f4f9ff")
    table.pack(pady=10)

    Label(table, text="Subject", bg="#dbe9f4", width=20).grid(row=0, column=0)
    Label(table, text="Marks", bg="#dbe9f4", width=10).grid(row=0, column=1)

    i = 1
    for sub in subjects:
        Label(table, text=sub, bg="white", width=20).grid(row=i, column=0)
        Label(table, text=marks[sub], bg="white", width=10).grid(row=i, column=1)
        i += 1

    Label(table, text="Total", bg="#b8d8ff").grid(row=i, column=0)
    Label(table, text=total, bg="#b8d8ff").grid(row=i, column=1)

    Label(table, text="Percentage", bg="#b8d8ff").grid(row=i+1, column=0)
    Label(table, text=str(percentage) + " %", bg="#b8d8ff").grid(row=i+1, column=1)

    # Result Status
    if passed:
        result_text = "PASS ✅"
        color = "green"
    else:
        result_text = "FAIL ❌"
        color = "red"

    Label(result_win, text="RESULT : " + result_text,
          font=("Segoe UI", 16, "bold"),
          fg=color, bg="#f4f9ff").pack(pady=20)

    if not passed:
        Label(result_win,
              text="Failed in: " + ", ".join(fail_subjects),
              fg="red", bg="#f4f9ff",
              font=label_font).pack()


Button(root, text="Generate Result",
       command=generate_result,
       bg="#2c7be5", fg="white",
       font=("Segoe UI", 12, "bold"),
       padx=20, pady=8).pack(pady=20)

root.mainloop()