kendaraan = {"bus": 100000,
             "truck": 250000,
             "mobil": 200000,
             }
saldo = 500000

jenis_kendaraan = input("masukan jenis kendaraan: ")

if jenis_kendaraan in kendaraan:
    saldo -= kendaraan[jenis_kendaraan]
    print("sisa saldo  anda: ", saldo)
else:
    print("tidak ada")
