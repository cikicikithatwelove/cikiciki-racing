# input nilai siswa
matematika = int(input("Masukan nilai matematika: "))
inggris = int(input("Masukan nilai bahasa inggris: "))
ipa = int(input("Masukan nilai IPA: "))

# hitung rata-rata
rata_rata = (matematika + inggris + ipa) / 3
print("Rata-rata nilai: ", rata_rata)

# cek kelulusan dengan nested if
if rata_rata >= 70:  # kondisi1 cek rata-rata
    if matematika >= 60 and inggris >= 60 and ipa >= 60:  # kondisi2 cek semua nilai
        print("LULUS semua mata pelajaran")
    else:
        print("Rata-rata cukup tapi ada nilai yang kurang")
else:
    print("TIDAK LULUS, rata-rata terlalu rendah")

# menentukan predikat berdasarkan rata-rata
if rata_rata >= 90:
    print("Predikat A")
elif rata_rata >= 80:
    print("Predikat B")
elif rata_rata >= 70:
    print("Predikat C")
else:
    print("Tidak Lulus")
