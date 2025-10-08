while True:
    bulan=int(input("Masukkan bulan(1-12) : "))
    tahun=int(input("Masukkan tahun : "))

    if bulan %2==0:
        hari=30
    elif bulan%2==1:
        hari=31
    elif bulan ==2:
        hari=28
        if (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0):
            hari = 29
        else:
            hari = 28
    else:
        print("angka bulan tidak ada")
        continue
    print(f"Jumlah hari pada bulan {bulan} tahun {tahun} adalah {hari} hari.\n")

    ulang=input("ulang input?(y/n) : ").lower()
    if ulang !="y":
     print("input selesai")
     break

