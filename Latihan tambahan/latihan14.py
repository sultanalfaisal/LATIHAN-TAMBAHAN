# menghitung mundur dengan melewati angka

for i in range (20, 0, -1): # rentang angka menghitung mundur dari 20 - 1
    if i % 4 == 0:
        continue            # akan melewati jika kelipatan 4
    print(i)
