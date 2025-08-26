# for-else untuk pengecekan pw

password = "pewe%123"
karakter_terlarang = "%$#"

for char in password:
    if char in karakter_terlarang:
        print(f"pw ada karakter terlarang!: '{char}'")
        break

else:
    print("pw kamu aman bre.")