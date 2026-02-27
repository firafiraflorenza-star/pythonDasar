import tkinter as tk  # mengimpor module tkinter
from tkinter import ttk  # import ttk() widget
from tkinter.messagebox import showinfo

# Init
window = tk.Tk()  # membuat object window berisi window Tk()
window.configure(bg="white")  # mengubah background window menjadi putih
window.geometry("300x200")  # mengubah size window dalam satuan pixel
window.resizable(False, False)  # window x,y tidak bisa diresize
window.title("Sapa")  # mengubah title window

# Variabel
NAMA_DEPAN = tk.StringVar()  # membuat variabel string
NAMA_BELAKANG = tk.StringVar()  # membuat variabel string

# Fungsi
def tombol_click():
    pesan = f"Hello {NAMA_DEPAN.get()} {NAMA_BELAKANG.get()}, Have nice day"
    showinfo(title="Hi", message=pesan)

# Frame input
input_frame = ttk.Frame(window)  # menggunakan widget ttk untuk memakai frame
input_frame.pack(padx=10, pady=10, fill="x", expand=True)

# Komponen
# 1. Label nama depan
nama_depan_label = ttk.Label(input_frame, text="Nama Depan:")
nama_depan_label.pack(padx=10, fill="x", expand=True)

# 2. Entry nama depan
nama_depan_entry = ttk.Entry(input_frame, textvariable=NAMA_DEPAN)
nama_depan_entry.pack(padx=10, fill="x", expand=True)

# 3. Label nama belakang
nama_belakang_label = ttk.Label(input_frame, text="Nama Belakang:")
nama_belakang_label.pack(padx=10, fill="x", expand=True)

# 4. Entry nama belakang
nama_belakang_entry = ttk.Entry(input_frame, textvariable=NAMA_BELAKANG)
nama_belakang_entry.pack(padx=10, fill="x", expand=True)

# 5. Tombol
tombol = ttk.Button(input_frame, text="Sapa", command=tombol_click)
tombol.pack(fill="x", expand=True, padx=10, pady=10)

window.mainloop()  # metode mainloop menjalankan program sampai aplikasi ditutup