# presentation/view/student_view.py
import tkinter as tk
from tkinter import ttk, messagebox


class StudentView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Data Mahasiswa - REST API & Clean Architecture")
        self.geometry("750x450")
        self.controller = None
        self.selected_nim = None  # NIM baris tabel yang sedang dipilih
        self._students = {}
        self._build_ui()

    def set_controller(self, controller):
        self.controller = controller

    def _build_ui(self):
        form = ttk.LabelFrame(self, text=" Form Data Mahasiswa ", padding=10)
        form.pack(fill="x", padx=10, pady=5)
        self.entries = {}
        for i, (key, label, width) in enumerate(
            [("nim", "NIM:", 25), ("nama", "Nama:", 30), ("jurusan", "Jurusan:", 25), ("ipk", "IPK:", 15)]
        ):
            r, c = divmod(i, 2)
            ttk.Label(form, text=label).grid(row=r, column=c * 2, sticky="w", pady=2)
            e = ttk.Entry(form, width=width)
            e.grid(row=r, column=c * 2 + 1, sticky="w", padx=5, pady=2)
            self.entries[key] = e

        btns = ttk.Frame(self, padding=5)
        btns.pack(fill="x", padx=10)
        ttk.Button(btns, text="Tambah", command=lambda: self.controller.add_student()).pack(side="left", padx=5)
        ttk.Button(btns, text="Update", command=lambda: self.controller.update_student()).pack(side="left", padx=5)
        ttk.Button(btns, text="Hapus", command=lambda: self.controller.delete_student()).pack(side="left", padx=5)
        ttk.Button(btns, text="Reset", command=self.clear_inputs).pack(side="left", padx=5)
        ttk.Button(btns, text="Refresh", command=lambda: self.controller.load_students()).pack(side="left", padx=5)

        self.status = tk.StringVar(value="Menghubungkan ke API...")
        ttk.Label(self, textvariable=self.status, padding=(10, 3)).pack(side="bottom", fill="x")

        tf = ttk.Frame(self, padding=10)
        tf.pack(fill="both", expand=True)
        cols = ("nim", "nama", "jurusan", "ipk")
        self.tree = ttk.Treeview(tf, columns=cols, show="headings")
        for col, text, w in [("nim", "NIM", 120), ("nama", "Nama Mahasiswa", 250),
                             ("jurusan", "Jurusan", 200), ("ipk", "IPK", 80)]:
            self.tree.heading(col, text=text)
            self.tree.column(col, width=w, anchor="center" if col == "ipk" else "w")
        sb = ttk.Scrollbar(tf, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        self.tree.bind("<<TreeviewSelect>>", self._on_row_select)

    def _on_row_select(self, _event):
        selection = self.tree.selection()
        if selection:
            # Ambil dari data asli, karena Tkinter bisa menghapus angka 0 di depan NIM.
            m = self._students[str(selection[0])]
            self.set_inputs(m.nim, m.nama, m.jurusan, f"{m.ipk:.2f}")
            self.selected_nim = m.nim

    def get_inputs(self):
        return tuple(self.entries[k].get().strip() for k in ("nim", "nama", "jurusan", "ipk"))

    def set_inputs(self, nim, nama, jurusan, ipk):
        for key, val in zip(("nim", "nama", "jurusan", "ipk"), (nim, nama, jurusan, ipk)):
            self.entries[key].delete(0, tk.END)
            self.entries[key].insert(0, val)

    def clear_inputs(self):
        self.set_inputs("", "", "", "")
        self.selected_nim = None
        self.tree.selection_remove(*self.tree.selection())

    def display_students(self, students):
        self.tree.delete(*self.tree.get_children())
        self._students = {m.nim: m for m in students}
        for m in students:
            self.tree.insert("", tk.END, iid=m.nim, values=(m.nim, m.nama, m.jurusan, f"{m.ipk:.2f}"))
        if self.selected_nim not in self._students:
            self.selected_nim = None

    def set_status(self, message):
        self.status.set(message)

    def set_busy(self, busy):
        self.configure(cursor="watch" if busy else "")
        self.update_idletasks()

    def show_info(self, title, message):
        messagebox.showinfo(title, message)

    def show_error(self, title, message):
        messagebox.showerror(title, message)

    def confirm(self, title, message):
        return messagebox.askyesno(title, message)
