"""Tkinter Student Data Entry Form (refactored from `sql.ipynb` Cell 12).

Fixes the original bug where `e1.delete(0, tk.END)` ran at startup instead of
clearing all input boxes after a successful save.
"""

from __future__ import annotations

from src.database import Student, StudentDatabase


def launch_gui(backend: str = "sqlite") -> None:
    """Launch the Tkinter Student Data Entry GUI."""
    import tkinter as tk
    from tkinter import messagebox

    db = StudentDatabase(backend=backend)

    root = tk.Tk()
    root.title(f"Student Data Entry ({backend.upper()})")
    root.geometry("500x360")
    root.configure(bg="#f1f5f9")

    fields = ["ID", "Name", "City", "Phone", "Email"]
    entries = {}

    for idx, label in enumerate(fields):
        tk.Label(root, text=label, font=("Arial", 12, "bold"), bg="#f1f5f9").grid(
            row=idx, column=0, padx=16, pady=10, sticky="w"
        )
        entry = tk.Entry(root, width=36, font=("Arial", 12))
        entry.grid(row=idx, column=1, padx=16, pady=10)
        entries[label] = entry

    def save_data() -> None:
        try:
            student = Student(
                student_id=int(entries["ID"].get().strip()),
                name=entries["Name"].get().strip(),
                city=entries["City"].get().strip(),
                phone=entries["Phone"].get().strip(),
                email=entries["Email"].get().strip(),
            )
            db.insert_student(student)
            for ent in entries.values():
                ent.delete(0, tk.END)
            messagebox.showinfo("Success", "Student record saved successfully.")
        except Exception as exc:
            messagebox.showerror("Error", str(exc))

    tk.Button(
        root, text="Save Record", font=("Arial", 12, "bold"),
        bg="#2563eb", fg="white", command=save_data, padx=16, pady=6,
    ).grid(row=len(fields), column=1, pady=18, sticky="e", padx=16)

    def on_close() -> None:
        db.close()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_close)
    root.mainloop()
