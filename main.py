
import os
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

FOLDERS = [
    "01_Video",
    "02_Audio",
    "03_Images",
    "04_Graphics",
    "05_Project",
    "06_Export"
]

BG = "#10131A"
PANEL = "#191F2B"
BLUE = "#3978F6"
WHITE = "#F4F6FA"
MUTED = "#929BAD"

def create_project():
    name = name_entry.get().strip()

    if not name:
        messagebox.showwarning("FrameFlow", "Loyiha nomini kiriting!")
        return

    date = datetime.now().strftime("%Y-%m-%d")
    folder_name = f"{name}_{date}"

    if os.path.exists(folder_name):
        messagebox.showerror("FrameFlow", "Bu loyiha allaqachon mavjud!")
        return

    try:
        os.makedirs(folder_name)

        for folder in FOLDERS:
            os.makedirs(os.path.join(folder_name, folder))

        path = os.path.abspath(folder_name)
        status_label.config(
            text="PROJECT CREATED SUCCESSFULLY",
            fg="#43D69A"
        )
        messagebox.showinfo(
            "FrameFlow",
            f"Loyiha muvaffaqiyatli yaratildi!\n\n{path}"
        )

    except OSError as error:
        messagebox.showerror("Xatolik", str(error))

root = tk.Tk()
root.title("FrameFlow | Video Project Manager")
root.geometry("720x520")
root.resizable(False, False)
root.configure(bg=BG)

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=45, pady=(35, 20))

tk.Label(
    header,
    text="FRAMEFLOW",
    font=("Segoe UI", 25, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w")

tk.Label(
    header,
    text="PROFESSIONAL VIDEO PROJECT MANAGER",
    font=("Segoe UI", 9),
    fg=MUTED,
    bg=BG
).pack(anchor="w", pady=(4, 0))

panel = tk.Frame(root, bg=PANEL, padx=30, pady=30)
panel.pack(fill="x", padx=45, pady=15)

tk.Label(
    panel,
    text="CREATE NEW PROJECT",
    font=("Segoe UI", 15, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w", pady=(0, 20))

tk.Label(
    panel,
    text="PROJECT NAME",
    font=("Segoe UI", 9, "bold"),
    fg=MUTED,
    bg=PANEL
).pack(anchor="w")

name_entry = tk.Entry(
    panel,
    font=("Segoe UI", 13),
    bg="#252D3B",
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat"
)
name_entry.pack(fill="x", ipady=12, pady=(8, 20))
name_entry.focus()

tk.Button(
    panel,
    text="CREATE PROJECT",
    font=("Segoe UI", 11, "bold"),
    bg=BLUE,
    fg=WHITE,
    activebackground="#285FCB",
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    command=create_project
).pack(fill="x", ipady=12)

status_label = tk.Label(
    root,
    text="READY TO CREATE YOUR PROJECT",
    font=("Segoe UI", 9, "bold"),
    fg=MUTED,
    bg=BG
)
status_label.pack(pady=25)

tk.Label(
    root,
    text="FRAMEFLOW  |  VERSION 1.0",
    font=("Segoe UI", 8),
    fg="#626D80",
    bg=BG
).pack(side="bottom", pady=18)

root.mainloop()
