import datetime as Hmph

# pesan doang :v 
print("Masukan Tanggal Lahir Mu\n")

# input user 
Tanggal = int(input("Masukan Tanggal : "))
Bulan   = int(input("Masukan Bulan   : "))
Tahun   = int(input("Masukan Tahun   : "))

Tanggal_Lahir    = Hmph.date(Tahun,Bulan,Tanggal)
Tanggal_Sekarang = Hmph.date.today()

# inti program 
Umur  = Tanggal_Sekarang - Tanggal_Lahir
Lebih = (Umur.days % 365) // 30
Umur  = Umur.days // 365
print()

# print hasil akhir 
print(f"Jadi Umur Anda {Umur}, Lebih {Lebih} Bulan")
print(f"Dan Lahir Hari {Tanggal_Lahir:%A}")
