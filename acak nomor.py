import random
angka_rahasia = random.randint(1, 20)
ronde = 0
max_ronde = 7

print("selamat datang")
print("masukan angka 1-20 dan jumlah ronde anda", max_ronde)

while(ronde < max_ronde):
    tebakan = int(input("masukan nomor: "))
    ronde += 1
    if (tebakan < angka_rahasia):
        print("terlalu kecil")
    elif (tebakan > angka_rahasia):
        print("terlalu besar")
    else:
        print("benar")
        break
    print(f"jumlah ronde anda {max_ronde - ronde}")
print("ronde anda sudah habis")
print("angka nya adalah ", angka_rahasia)