import tkinter as tk
from tkinter import messagebox
import random
import string

# ================= MAIN WINDOW ================= #

root = tk.Tk()
root.title("Advanced Password Generator")
root.geometry("700x600")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

# ================= FUNCTIONS ================= #

def generate_password():

    try:
        length = int(length_entry.get())

        if length < 4:
            messagebox.showerror(
                "Error",
                "Password length should be at least 4"
            )
            return

        characters = ""

        # Character Sets
        lowercase = string.ascii_lowercase
        uppercase = string.ascii_uppercase
        numbers = string.digits
        symbols = string.punctuation

        password = []

        # Lowercase
        if lowercase_var.get():
            characters += lowercase
            password.append(random.choice(lowercase))

        # Uppercase
        if uppercase_var.get():
            characters += uppercase
            password.append(random.choice(uppercase))

        # Numbers
        if numbers_var.get():
            characters += numbers
            password.append(random.choice(numbers))

        # Symbols
        if symbols_var.get():
            characters += symbols
            password.append(random.choice(symbols))

        # Validation
        if characters == "":
            messagebox.showerror(
                "Error",
                "Select at least one character type"
            )
            return

        # Remaining Characters
        remaining_length = length - len(password)

        for _ in range(remaining_length):
            password.append(random.choice(characters))

        # Shuffle Password
        random.shuffle(password)

        final_password = "".join(password)

        # Show Password
        password_entry.delete(0, tk.END)
        password_entry.insert(0, final_password)

        # Strength Check
        check_strength(final_password)

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter valid password length"
        )


# ================= PASSWORD STRENGTH ================= #

def check_strength(password):

    strength = 0

    if len(password) >= 8:
        strength += 1

    if any(char.isupper() for char in password):
        strength += 1

    if any(char.islower() for char in password):
        strength += 1

    if any(char.isdigit() for char in password):
        strength += 1

    if any(char in string.punctuation for char in password):
        strength += 1

    # Strength Levels
    if strength <= 2:
        strength_label.config(
            text="Weak Password",
            fg="red"
        )

    elif strength <= 4:
        strength_label.config(
            text="Medium Password",
            fg="orange"
        )

    else:
        strength_label.config(
            text="Strong Password",
            fg="green"
        )


# ================= COPY PASSWORD ================= #

def copy_password():

    password = password_entry.get()

    if password == "":
        messagebox.showerror(
            "Error",
            "Generate password first"
        )
        return

    root.clipboard_clear()
    root.clipboard_append(password)

    messagebox.showinfo(
        "Copied",
        "Password copied to clipboard"
    )


# ================= RESET ================= #

def reset_fields():

    length_entry.delete(0, tk.END)

    password_entry.delete(0, tk.END)

    lowercase_var.set(True)
    uppercase_var.set(True)
    numbers_var.set(True)
    symbols_var.set(True)

    strength_label.config(text="")


# ================= TITLE ================= #

title = tk.Label(
    root,
    text="Advanced Password Generator",
    font=("Arial", 24, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title.pack(pady=20)

# ================= INPUT FRAME ================= #

input_frame = tk.Frame(
    root,
    bg="#2d2d2d",
    padx=30,
    pady=30
)

input_frame.pack(pady=20)

# Password Length
tk.Label(
    input_frame,
    text="Password Length",
    font=("Arial", 13),
    bg="#2d2d2d",
    fg="white"
).grid(row=0, column=0, sticky="w", pady=10)

length_entry = tk.Entry(
    input_frame,
    font=("Arial", 13),
    width=25
)

length_entry.grid(row=0, column=1, pady=10)

# ================= CHECKBOXES ================= #

lowercase_var = tk.BooleanVar(value=True)
uppercase_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(
    input_frame,
    text="Include Lowercase",
    variable=lowercase_var,
    font=("Arial", 12),
    bg="#2d2d2d",
    fg="white",
    selectcolor="#1e1e1e"
).grid(row=1, column=0, sticky="w", pady=5)

tk.Checkbutton(
    input_frame,
    text="Include Uppercase",
    variable=uppercase_var,
    font=("Arial", 12),
    bg="#2d2d2d",
    fg="white",
    selectcolor="#1e1e1e"
).grid(row=2, column=0, sticky="w", pady=5)

tk.Checkbutton(
    input_frame,
    text="Include Numbers",
    variable=numbers_var,
    font=("Arial", 12),
    bg="#2d2d2d",
    fg="white",
    selectcolor="#1e1e1e"
).grid(row=3, column=0, sticky="w", pady=5)

tk.Checkbutton(
    input_frame,
    text="Include Symbols",
    variable=symbols_var,
    font=("Arial", 12),
    bg="#2d2d2d",
    fg="white",
    selectcolor="#1e1e1e"
).grid(row=4, column=0, sticky="w", pady=5)

# ================= BUTTONS ================= #

button_frame = tk.Frame(root, bg="#1e1e1e")

button_frame.pack(pady=20)

# Generate Button
tk.Button(
    button_frame,
    text="Generate Password",
    font=("Arial", 12, "bold"),
    bg="green",
    fg="white",
    width=20,
    command=generate_password
).grid(row=0, column=0, padx=10)

# Copy Button
tk.Button(
    button_frame,
    text="Copy Password",
    font=("Arial", 12, "bold"),
    bg="blue",
    fg="white",
    width=20,
    command=copy_password
).grid(row=0, column=1, padx=10)

# Reset Button
tk.Button(
    button_frame,
    text="Reset",
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
    width=20,
    command=reset_fields
).grid(row=0, column=2, padx=10)

# ================= PASSWORD OUTPUT ================= #

tk.Label(
    root,
    text="Generated Password",
    font=("Arial", 14, "bold"),
    bg="#1e1e1e",
    fg="white"
).pack(pady=10)

password_entry = tk.Entry(
    root,
    font=("Arial", 16),
    width=40,
    justify="center"
)

password_entry.pack(pady=10)

# ================= STRENGTH LABEL ================= #

strength_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold"),
    bg="#1e1e1e"
)

strength_label.pack(pady=10)

# ================= FOOTER ================= #

footer = tk.Label(
    root,
    text="Internship Level Python Project",
    font=("Arial", 11),
    bg="#1e1e1e",
    fg="gray"
)

footer.pack(side="bottom", pady=10)

# ================= RUN APP ================= #

root.mainloop()