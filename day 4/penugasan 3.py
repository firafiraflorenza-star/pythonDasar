import tkinter as tk
from tkinter import ttk, messagebox

BIAYA_PER_JAM = 2000

def hitung_biaya():
    try:
        no_plat = entry_plat.get()
        masuk = int(entry_masuk.get())
        keluar = int(entry_keluar.get())

        if keluar < masuk:
            messagebox.showerror("Error", "Waktu keluar harus lebih besar dari waktu masuk!")
            return

        lama = keluar - masuk
        biaya = lama * BIAYA_PER_JAM

        entry_biaya.delete(0, tk.END)
        entry_biaya.insert(0, f"{biaya}")

        # Masukkan ke tabel
        tree.insert("", tk.END, values=(no_plat, masuk, keluar, biaya))

        # Kosongkan input
        entry_plat.delete(0, tk.END)
        entry_masuk.delete(0, tk.END)
        entry_keluar.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Input Error", "Masukkan data dengan benar!")

# ================= GUI =================
root = tk.Tk()
root.title("Aplikasi Parkir")
root.geometry("750x450")

# ====== Frame Kiri (Input) ======
frame_kiri = tk.Frame(root)
frame_kiri.pack(side=tk.LEFT, padx=20, pady=20)

tk.Label(frame_kiri, text="No Plat Polisi").grid(row=0, column=0, sticky="w")
entry_plat = tk.Entry(frame_kiri)
entry_plat.grid(row=0, column=1)

tk.Label(frame_kiri, text="Waktu Masuk (Jam)").grid(row=1, column=0, sticky="w")
entry_masuk = tk.Entry(frame_kiri)
entry_masuk.grid(row=1, column=1)

tk.Label(frame_kiri, text="Waktu Keluar (Jam)").grid(row=2, column=0, sticky="w")
entry_keluar = tk.Entry(frame_kiri)
entry_keluar.grid(row=2, column=1)

tk.Label(frame_kiri, text="Biaya").grid(row=3, column=0, sticky="w")
entry_biaya = tk.Entry(frame_kiri)
entry_biaya.grid(row=3, column=1)

tk.Button(frame_kiri, text="Hitung", command=hitung_biaya).grid(row=4, columnspan=2, pady=10)

# ====== Frame Kanan (Info Biaya) ======
frame_kanan = tk.Frame(root)
frame_kanan.pack(side=tk.RIGHT, padx=20)

tk.Label(frame_kanan, text="Biaya Per Jam", font=("Arial", 14)).pack()
tk.Label(frame_kanan, text="Rp. 2.000", font=("Arial", 24), fg="red").pack()

# ====== Tabel ======
columns = ("No Plat", "Masuk", "Keluar", "Biaya")
tree = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120)

tree.pack(pady=20)

root.mainloop()