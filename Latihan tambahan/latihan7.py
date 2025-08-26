# latihan 7 --- Pola akumulator dengan while
N = int(input("masukan angka N: "))

i = 1
total = 0

while i <= N:
    total += i ** 2
    i += 1

print(f"jumlah kuadrat dari {N} bilangan pertama adalah: {total}")