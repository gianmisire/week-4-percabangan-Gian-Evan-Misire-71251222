suhu = input("Masukkan suhu tubuh yang ingin di cek: ")
try:
    if suhu >= 38:
        print("suhu tinggi anda sedang demam.")
    else:
        print("suhu normal.")
except:
    print("inputan salah, pastikan anda memasukkan angka.")

bilangan = int(input("Masukkan bilangan yang ingin di cek: "))
try:
    if bilangan > 0:
        print("bilangan positif.")
    elif bilangan < 0:
        print("bilangan negatif.")
    else:
        print("bilangan nol.")
except:
    print("inputan salah, pastikan anda memasukkan angka.")
    
a = int(input("Masukkan bilangan pertama: "))
b = int(input("Masukkan bilangan kedua: "))
C = int(input("Masukkan bilangan ketiga: "))
try:
    if a > b and a > C:
        print("bilangan terbesar adalah: ", a)
    elif b > a and b > C:
        print("bilangan terbesar adalah: ", b)
    else:
        print("bilangan terbesar adalah: ", C)
except:
    print("inputan salah, pastikan anda memasukkan angka.")