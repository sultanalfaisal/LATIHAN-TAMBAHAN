# Simulasi password lockout

password_benar = "adadeh123"
maks_percobaan = 3

for percobaan in range (maks_percobaan):
    pw = input("masukan pw: ")
    if pw == password_benar:
        print("login berhasil!")
        break
    else:
        sisa = maks_percobaan - percobaan - 1
        print(f"maaf, pw salah! sisa percobaan: {sisa}")
else:
    print("akun kamu terkunci!")
