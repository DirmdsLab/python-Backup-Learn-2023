print("Operasi String")

# hitung panjang string 
Nama = "LordTuru"
print(Nama)
print("Panjang String Nama :",len(Nama))

# cek apa ada komponen tersebut di string 
Status = "T" in Nama
print("Adakah Ada T? :",Status)

print("Adakah L Di dalam Nama? :",("L" in Nama))
print("Tidak adakah X di nama? :",("X" not in Nama))

print("\n")
print(Nama)
print("Index Ke 1 :",Nama[0])
print("Index Ke 7 :",Nama[7])
print("Index Ke 0 tapi dari belakang -8 :",Nama[-8])
print("Index range 4 - 7 :",Nama[4:8])
print(Nama)
print("Index slicing 1,3,5,7",Nama[1:8:2])

print("Paling kecil dan besar")
nama2 = "ABCabc"
print(min(nama2))
print(max(nama2))

# print ascii 
String1 = "A" # 65
print("Nilai String1 :",ord(String1))
print("Nilai b :",ord("b"))
print("Nilai Char Dari 67 :",chr(67))

# jumlah hufuf 
print("Jumlah u Dalam LordTuru :",Nama.count("u"))

# jadikan huruf besar semua 
print("Jadi Besarlah :",Nama.upper())
print("Jadi Besarlah :",Nama.lower())

# apakah besar 
StatusBesar = Nama.isupper()
print(StatusBesar) # berlaku juga untuk sebaliknya

# copy aja malas :v 
# islower() <- untuk pengecekan apakah lower case semua
# isalpha() <- untuk mengecek apakah huruf semua
# isalnum() <- apakah huruf dan angka
# isdecimal() <- apakah numeric
# isspace() <- apakah isinya spasi, tab dan enter (newline \n)
# istitle() <- huruf pertama setiap kata upper case
# print("\n")
# kiri = "Kiri".ljust(0)
# kanan = "kanan".rjust(20)
# print(kiri)
# print(kanan)

# micro dari string mana tahu guna nanti cari aja di webnya