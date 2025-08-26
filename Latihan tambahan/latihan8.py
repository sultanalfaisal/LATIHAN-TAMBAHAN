# latihan 8 --- iterasi string dengan continue

kalimat = input("Masukkan kalimat: ")
vokal = "aiueoAIUEO"
hasil = ""

for huruf in kalimat:
    if huruf in vokal:
        continue  # Lewati huruf vokal
    hasil += huruf

print("Hasil kalimat kalo tanpa vokal:", hasil)