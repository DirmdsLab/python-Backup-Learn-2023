Data1 = ["LordTuru","Ahumm","Hmph"]
print(f"Isi Data 1 : {Data1}\nAlamat Memory : {hex(id(Data1))}")

Data2 = Data1
print(f"Isi Data 2 : {Data2}\nAlamat Memory : {hex(id(Data2))}")

Data1.sort()
print("\nSetelah Data 1 Di sort")
print(f"Isi Data 1 : {Data1}\nAlamat Memory : {hex(id(Data1))}")
print(f"Isi Data 2 : {Data2}\nAlamat Memory : {hex(id(Data2))}")

Data2.remove("Hmph")
print("\nData 2 remove Hmph")
print(f"Isi Data 1 : {Data1}\nAlamat Memory : {hex(id(Data1))}")
print(f"Isi Data 2 : {Data2}\nAlamat Memory : {hex(id(Data2))}")

Data3 = Data1.copy()
print("\nData 3 hasil copy Data 1")
print(f"Isi Data 1 : {Data1}\nAlamat Memory : {hex(id(Data1))}")
print(f"Isi Data 2 : {Data2}\nAlamat Memory : {hex(id(Data2))}")
print(f"Isi Data 3 : {Data3}\nAlamat Memory : {hex(id(Data3))}")

Data3.remove("Ahumm")
print("\nData 3 remove Ahumm")
print(f"Isi Data 1 : {Data1}\nAlamat Memory : {hex(id(Data1))}")
print(f"Isi Data 2 : {Data2}\nAlamat Memory : {hex(id(Data2))}")
print(f"Isi Data 3 : {Data3}\nAlamat Memory : {hex(id(Data3))}")

print("\nJadi Hasilnya simpulkan aja sendiri :v")
# dah itu aja 