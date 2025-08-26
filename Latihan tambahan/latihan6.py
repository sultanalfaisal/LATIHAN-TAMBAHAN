# latihan 6 --- Validasi input dengan while(umur)

while True:
    try:
        Umur = int(input("masukan umur lu sekarang: "))
        # mengecek apakah umur sesuai dengan rentang yang wajar
        if 0 <= Umur <= 100:
            print(f"Nice! umur lu itu {Umur} tahun.")
            break
        else:
            print("umurnya harus di antara 0 sampe 100")

    except ValueError:
        print("input ga valid, masukin pake angka jangan ama selain itu")
