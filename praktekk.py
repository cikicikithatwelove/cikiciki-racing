nilai = float(input("masukkan nilai ujian anda: "))

print("===========================================")

#1. operator perbandingan dasar
if nilai >= 75:
    print("Selamat kamu lulus!")                    # >= artinya nilai sama atau lebih dari 75
else:
    print("Maaf kamu belum lulus")                  # ketika nilai kurang dari 75

#2. operator perbandingan lain
if nilai ==100:
    print("Nilai sempurna")                         # berati sama persis nilainya
elif nilai != 100:
    print("Nilai kamu belum sempurna")              # != artinya tidak sama dengan nilainya

#3. operator logika AND                             # AND artinya harus memenuhi 2 kondisi tersebut
if nilai >= 85 and nilai <= 100:
    print("Predikat: A")
                                                   
#4. operator logika OR                              # OR berati salah satu kondisi terpenuhi
if nilai < 50 or nilai > 90:
    print("remedial atau berprestasi")
                                                     
#5. operator logika NOT                             # NOT berati membalik hasih kondisi atau bukan dari kondisinya
if not (nilai < 75):
    print("kamu tidak perlu mengikuti ujian ulang")
    
print("===========================================")