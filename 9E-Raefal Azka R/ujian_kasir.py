menu = {
    "seblak watahel":10000,
    "teh kotak":5000,
    "teh pucuk":5000,
    "batagor"   :5000,
    "lemon tea":7000,
    "indomie"   :7000,
    "ferarri laferarri":90000000000,
    "koenigsegg jesko":100000000000
} 
while True:
    print("=================== Daftar Menu ===================")
    for i in menu:
        print(i, "\t harga : ", menu[i])
    print("Pembeli Mendapatkan Diskon 10% Jika Memiliki")
    print("Kartu Member Kantin.")
    print("===================================================")

    nama = input("Masukkan Nama : ")
    Beli = input("Pilih Menu (ketik sesuai dengan pesanan!) : ")
    jumlah = int(input("Jumlah Pesanan : "))
    bayar = jumlah * menu[Beli]
    nanya = input("Apakah mempunya kartu member? (Y/N) : ")
    if nanya == "y" or nanya=="Y":
        diskon = bayar*10/100
        total = bayar - diskon
    if nanya == "n" or nanya=="N":
        total = bayar

    print("\t")
    print("============== Struk Pembayaran ==============")
    print("nama                     : ",nama)
    print("menu yang dipesan        : ",Beli)
    print("Jumlah yang dipesan      : ",jumlah)
    print("Jumlah biaya             : ",bayar)
    print("Total biaya              : ",total)
    print("==============================================")
    print("\t")
    print("Terimakasih sudah berbalanja disini datang")
    print("lagi lain waktu yaksz!!")
    print("\t")
    print("==============================================")
    print("\t")

    nanya2 = input("Apakah ingin membeli lagi? (Y/N) : ")
    if nanya2 == "y" or nanya2=="Y":
        print("silahkan pilih kembali")
    if nanya2 == "n" or nanya2=="N":
        print("Okee, Terimakasih telah berbelanja")
        break
