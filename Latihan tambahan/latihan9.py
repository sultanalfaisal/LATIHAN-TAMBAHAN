# latiha 9 --- mencari bilangan prima pertama

jumlah_prima = 0
angka = 2 # maksudnnya mulainnya dari 2

while jumlah_prima < 10:
    prima = True
    # ngecek apakah angka prima
    for x in range(2,angka):
        if angka % x == 0:
            prima = False
            break

    if prima:
        print(angka)
        jumlah_prima += 1
    angka += 1