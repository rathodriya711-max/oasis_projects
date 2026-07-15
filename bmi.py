import tkinter as tk
from tkinter import ttk, messagebox
import csv
from datetime import datetime
import matplotlib.pyplot as plt

root = tk.Tk()
root.title("Advanced BMI Calculator")
root.geometry("1000x700")
root.config(bg="#1e1e1e")

# ================= FUNCTIONS ================= #

def calculate_bmi():
    try:
        name = name_entry.get().strip()
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if not name:
            return messagebox.showerror("Error", "Enter your name")

        if not (10 <= weight <= 300):
            return messagebox.showerror("Error", "Weight must be 10-300 kg")

        if not (0.5 <= height <= 2.5):
            return messagebox.showerror("Error", "Height must be 0.5-2.5 m")

        bmi = round(weight / height**2, 2)

        category = (
            "Underweight" if bmi < 18.5 else
            "Normal" if bmi < 25 else
            "Overweight" if bmi < 30 else
            "Obese"
        )

        result_label.config(
            text=f"{name}'s BMI = {bmi}\nCategory = {category}"
        )

        save_data(name, weight, height, bmi, category)
        load_data()

    except:
        messagebox.showerror("Error", "Enter valid values")

# ================= SAVE DATA ================= #

def save_data(name, weight, height, bmi, category):

    file = "bmi_data.csv"

    try:
        open(file, "r")
        exists = True
    except:
        exists = False

    with open(file, "a", newline="") as f:
        writer = csv.writer(f)

        if not exists:
            writer.writerow(
                ["Date", "Name", "Weight", "Height", "BMI", "Category"]
            )

        writer.writerow([
            datetime.now().strftime("%d-%m-%Y %H:%M"),
            name, weight, height, bmi, category
        ])

# ================= LOAD DATA ================= #

def load_data():

    tree.delete(*tree.get_children())

    try:
        with open("bmi_data.csv", "r") as f:

            reader = csv.reader(f)
            next(reader)

            for row in reader:
                tree.insert("", tk.END, values=row)

    except:
        pass

# ================= DELETE ================= #

def delete_selected():

    item = tree.selection()

    if not item:
        return messagebox.showerror("Error", "Select a row")

    rows = []

    with open("bmi_data.csv", "r") as f:
        reader = csv.reader(f)
        headings = next(reader)

        selected = tree.item(item)["values"]

        for row in reader:
            if row != [str(i) for i in selected]:
                rows.append(row)

    with open("bmi_data.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headings)
        writer.writerows(rows)

    load_data()

# ================= CLEAR ================= #

def clear_data():

    if messagebox.askyesno("Confirm", "Delete all records?"):

        with open("bmi_data.csv", "w", newline="") as f:
            csv.writer(f).writerow(
                ["Date", "Name", "Weight", "Height", "BMI", "Category"]
            )

        load_data()

# ================= RESET ================= #

def reset_fields():

    for e in [name_entry, weight_entry, height_entry]:
        e.delete(0, tk.END)

    result_label.config(text="")

# ================= GRAPH ================= #

def show_graph():

    item = tree.selection()

    if not item:
        return messagebox.showerror("Error", "Select a user")

    name = tree.item(item)["values"][1]

    dates, bmi = [], []

    with open("bmi_data.csv", "r") as f:

        reader = csv.reader(f)
        next(reader)

        for row in reader:

            if row[1] == name:
                dates.append(row[0])
                bmi.append(float(row[4]))

    plt.figure(figsize=(10,5))

    plt.plot(dates, bmi, marker="o", linewidth=3)

    plt.axhline(y=18.5, linestyle="--")
    plt.axhline(y=25, linestyle="--")
    plt.axhline(y=30, linestyle="--")

    plt.title(f"{name}'s BMI Report")
    plt.xticks(rotation=45)
    plt.grid()
    plt.tight_layout()
    plt.show()

# ================= TITLE ================= #

tk.Label(
    root,
    text="Advanced BMI Calculator",
    font=("Arial", 28, "bold"),
    bg="#1e1e1e",
    fg="white"
).pack(pady=20)

# ================= INPUT FRAME ================= #

frame = tk.Frame(root, bg="#2d2d2d", padx=25, pady=25)
frame.pack()

labels = ["Name", "Weight (kg)", "Height (m)"]
entries = []

for i, text in enumerate(labels):

    tk.Label(
        frame,
        text=text,
        font=("Arial", 13),
        bg="#2d2d2d",
        fg="white"
    ).grid(row=i, column=0, padx=10, pady=10)

    e = tk.Entry(frame, font=("Arial", 13), width=30)
    e.grid(row=i, column=1, pady=10)

    entries.append(e)

name_entry, weight_entry, height_entry = entries

# ================= BUTTONS ================= #

btn_frame = tk.Frame(root, bg="#1e1e1e")
btn_frame.pack(pady=20)

buttons = [
    ("Calculate", "green", calculate_bmi),
    ("Reset", "red", reset_fields),
    ("Show Graph", "blue", show_graph),
    ("Clear All", "orange", clear_data),
    ("Delete Selected", "purple", delete_selected)
]

for i, (text, color, cmd) in enumerate(buttons):

    tk.Button(
        btn_frame,
        text=text,
        bg=color,
        fg="white",
        width=15,
        font=("Arial", 12, "bold"),
        command=cmd
    ).grid(row=0, column=i, padx=10)

# ================= RESULT ================= #

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 18, "bold"),
    bg="#1e1e1e",
    fg="cyan"
)

result_label.pack(pady=15)

# ================= TABLE ================= #

table = tk.Frame(root)
table.pack(fill="both", expand=True, padx=20, pady=20)

cols = ("Date", "Name", "Weight", "Height", "BMI", "Category")

tree = ttk.Treeview(table, columns=cols, show="headings")

for c in cols:
    tree.heading(c, text=c)
    tree.column(c, width=150, anchor="center")

tree.pack(fill="both", expand=True)

load_data()

root.mainloop()