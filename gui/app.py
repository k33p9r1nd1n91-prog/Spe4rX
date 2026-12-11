"""GUI for Spe4rX using Tkinter (cross-platform)."""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from state.program_scope import ProgramScope

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Spe4rX")
        self.geometry("700x500")
        frm = ttk.Frame(self, padding=10)
        frm.pack(fill="both", expand=True)
        ttk.Label(frm, text="Program:").grid(row=0, column=0, sticky="w")
        self.program = ttk.Combobox(frm, values=ProgramScope().list_programs())
        self.program.grid(row=0, column=1, sticky="ew")
        ttk.Label(frm, text="Domain:").grid(row=1, column=0, sticky="w")
        self.domain = ttk.Entry(frm)
        self.domain.grid(row=1, column=1, sticky="ew")
        ttk.Button(frm, text="Run Recon", command=self.run).grid(row=2, column=0, columnspan=2, pady=10)
        self.log = tk.Text(frm, height=20)
        self.log.grid(row=3, column=0, columnspan=2, sticky="nsew")
        frm.columnconfigure(1, weight=1)
        frm.rowconfigure(3, weight=1)

    def run(self):
        prog = self.program.get()
        dom = self.domain.get()
        cmd = [sys.executable, "main.py"]
        if prog: cmd += ["--program", prog]
        if dom: cmd += ["--domain", dom]
        self.log.insert("end", f"Running: {' '.join(cmd)}\n")
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(os.path.dirname(__file__)))
            self.log.insert("end", r.stdout + r.stderr + "\n")
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    App().mainloop()
