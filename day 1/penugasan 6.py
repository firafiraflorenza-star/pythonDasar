nilai_siswa = 60
mengulang = "Tidak"

while True:
    if nilai_siswa >= 75:
        print("Tuntas")
        break
    else:
        if mengulang == "Ya":
            nilai_siswa = 80
            continue
        else:
            print("Tidak Tuntas")
            break