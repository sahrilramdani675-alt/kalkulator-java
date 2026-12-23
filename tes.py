print("SELAMAT DATANG DI KEDAI KAMI")
menu = {"kopi": 10000,
         "teh": 8000,
           "jus": 12000,
            "nasi goreng": 15000, }
print("Menu kami:", menu)
pesanan = input("masukan pesanan anda:")
jumlah = int(input("masukan jumklah pesanan anda:"))
for i in menu:
    if jumlah >= 5:
        print ("anda mendapatkan diskon 10%[1]")
        total = (menu[pesanan] * jumlah * 0.9)
    else:
        total = (menu[pesanan] * jumlah)
print("total anda:", total)
print("terimakasih")