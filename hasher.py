
import tkinter as tk
from tkinter import filedialog, messagebox
import os
import checker

DATABASE = os.path.abspath("integrity.json")


def browse():
    folder = filedialog.askdirectory()

    if folder:
        entry.delete(0, tk.END)
        entry.insert(0, folder)


def save():
    folder = entry.get()

    if not os.path.isdir(folder):
        messagebox.showerror(
            "Error", "Select a valid folder."
        )
        return

    if os.path.exists(DATABASE):
        confirm = messagebox.askyesno(
            "Confirm", "Replace existing baseline?"
        )

        if not confirm:
            return

    try:
        checker.save_baseline(folder, DATABASE)

        messagebox.showinfo(
            "Success", "Baseline saved!"
        )

    except (OSError, ValueError) as error:
        messagebox.showerror("Error", str(error))


def verify():
    folder = entry.get()

    output.delete("1.0", tk.END)

    try:
        results = checker.verify_integrity(
            folder, DATABASE
        )

        for result in results:
            output.insert(tk.END, result + "\n")

        if not results:
            output.insert(tk.END, "No files found.")

    except (OSError, ValueError, KeyError, TypeError) as error:
        messagebox.showerror("Error", str(error))


window = tk.Tk()
window.title("File Integrity Checker")
window.geometry("650x450")

heading = tk.Label(
    window,
    text="File Integrity Checker",
    font=("Arial", 22)
)
heading.pack(pady=15)

entry = tk.Entry(window, width=65)
entry.pack(pady=5)

tk.Button(
    window,
    text="Browse Folder",
    command=browse
).pack(pady=5)

tk.Button(
    window,
    text="Save Baseline",
    command=save
).pack(pady=5)

tk.Button(
    window,
    text="Verify Integrity",
    command=verify
).pack(pady=5)

output = tk.Text(window, height=12, width=70)
output.pack(pady=10)

window.mainloop()
