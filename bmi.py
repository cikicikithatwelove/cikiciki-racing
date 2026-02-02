berat = int(input("masukkan berat badan anda:"))
tinggi = int(input("masukkan tinggi badan anda dalam meter:"))

print("berat badan anda", berat)
print("tinggi badan anda", tinggi)

bmi = berat / tinggi

print("bmi anda", bmi)

if bmi < 18.5 :
    print ("Kamu Kurus")

elif bmi < 24.9 :
    print ("Berat Badan Anda Ideal")

elif bmi < 29.9 :
    print ("Berat Badan Anda Gemuk")

else :
    print ("OBESITAS!!!")