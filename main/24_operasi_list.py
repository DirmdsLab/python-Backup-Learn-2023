data = ["Hmph","Ahumm"]
print(data)

print("\nReadData dari index")
print(data[1])

print("\nReadData dari index")
print(f"{data[-2]}")

print("\nAmbil panjang data")
print(f"panjang data : {len(data)}")

print("\nData sebelum di tambah")
print(data)
print("Dari di tampah pada index 1")
data.insert(1,"Lord")
print(data)

print("\ntambah bagian akhir")
data.append("MendingTuru")
print(data)

print("\nGabung dg data lain")
data2 = ["Dahlah","^_^"]
data.extend(data2)
print(data)

print("\nRubah data sesuai index")
data[1] = "LordTuru"
print(data)

print("\nRemove Data sesuai nama 'MendingTuru'")
data.remove("MendingTuru")
print(data)

print("\nRemove data paling akhir")
data.pop()
print(data)

# dah itu aja ^_^