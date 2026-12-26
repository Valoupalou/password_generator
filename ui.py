import tkinter as tk
from generator import Generator

def generate_password():
    # 1. Get the selected length from the radio buttons
    length = length_var.get()
    
    # 2. Generate the password using your class
    generator = Generator(length)
    password = generator.generating_password()
    
    # 3. Display the password in the Entry box
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)
    status_label.config(text="Password generated!", fg="#2e7d32")

def copy_to_clipboard():
    password = password_entry.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        status_label.config(text="Copied to clipboard!", fg="#1565c0")

# --- Window Setup ---
root = tk.Tk()
root.title("Password Generator")
root.geometry("420x260")
root.resizable(False, False)
root.config(bg="#f4f6f8")

# Main container with padding
frame = tk.Frame(root, bg="#f4f6f8", padx=25, pady=20)
frame.pack(expand=True, fill="both")

# --- Title ---
title_label = tk.Label(
    frame, text="Password Generator", font=("Helvetica", 16, "bold"),
    bg="#f4f6f8", fg="#222222"
)
title_label.pack(pady=(0, 15))

# --- Length Selection (Radio Buttons) ---
length_frame = tk.Frame(frame, bg="#f4f6f8")
length_frame.pack(pady=(0, 15))

tk.Label(
    length_frame, text="Length:", font=("Helvetica", 10),
    bg="#f4f6f8", fg="#555555"
).pack(side="left", padx=(0, 10))

length_var = tk.IntVar(value=16)  # Default to 16

for size in (16, 32, 64):
    rb = tk.Radiobutton(
        length_frame, text=str(size), variable=length_var, value=size,
        font=("Helvetica", 10), bg="#f4f6f8", activebackground="#f4f6f8"
    )
    rb.pack(side="left", padx=6)

# --- Output Box (Using Entry so users can select/copy) ---
password_entry = tk.Entry(
    frame, font=("Courier", 11), justify="center",
    bd=1, relief="solid", width=36
)
password_entry.pack(pady=(0, 15), ipady=6)

# --- Buttons ---
btn_frame = tk.Frame(frame, bg="#f4f6f8")
btn_frame.pack()

generate_btn = tk.Button(
    btn_frame, text="Generate", command=generate_password,
    font=("Helvetica", 10, "bold"), bg="#2563eb", fg="white",
    activebackground="#1d4ed8", activeforeground="white",
    bd=0, padx=16, pady=6, cursor="hand2"
)
generate_btn.pack(side="left", padx=6)

copy_btn = tk.Button(
    btn_frame, text="Copy", command=copy_to_clipboard,
    font=("Helvetica", 10), bg="#e5e7eb", fg="#111827",
    activebackground="#d1d5db", bd=0, padx=16, pady=6, cursor="hand2"
)
copy_btn.pack(side="left", padx=6)

# --- Status Feedback ---
status_label = tk.Label(
    frame, text="", font=("Helvetica", 9), bg="#f4f6f8"
)
status_label.pack(pady=(12, 0))

root.mainloop()
