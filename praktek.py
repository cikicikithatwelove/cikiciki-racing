#input nilai siswa
matematika = int(input("Masukan nilai matematika: "))
inggris = int(input("Masukan nilai bahasa inggris: "))
ipa = int(input("Masukan nilai IPA: "))

#hitung rata-rata
rata_rata = (matematika + inggris + ipa) / 3
print("rata-rata nilai: ", rata_rata)

#nested if untuk cek kelulusan
if rata_rata >= 70 : #kondisi1 cek rata-rata
    if matematika >= 90 and inggris >= 90 and ipa >= 90: # #kondisi2 cek semua nilai
        print("lulus, predikat A")
    else: matematika >= 80 and inggris >= 80 and ipa >= 80
else: print("lulus, predikat B")

