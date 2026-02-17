print("Program kalkulator Python\n")

# input user 
Input1    = float(input("Masukan Angka Pertama        : "))
InputOpsi = input("Pilih Opsi ( + , - , * , / ) : ")
Input2    = float(input("Masukan Angka Kedua          : "))
print()

# inti program 
if InputOpsi == "+" :
    print(f"Hasil Penjumlahan Dari {Input1} {InputOpsi} {Input2} = {(Input1+Input2)}")
elif InputOpsi == "-" : 
    print(f"Hasil Penjumlahan Dari {Input1} {InputOpsi} {Input2} = {(Input1-Input2)}")
elif InputOpsi == "*" : 
    print(f"Hasil Penjumlahan Dari {Input1} {InputOpsi} {Input2} = {(Input1*Input2)}")
elif InputOpsi == "/" : 
    print(f"Hasil Penjumlahan Dari {Input1} {InputOpsi} {Input2} = {(Input1/Input2)}")
else : print("Sepertinya Ada kesalahan ^_^")

print("Akhir Program")