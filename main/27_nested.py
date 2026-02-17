# data biasa 
data_biasa = [1,2,3,4,5]
print(data_biasa,"\n")

# data 2d 
data1 = [1,2]
data2 = [9,0]
data3 = [data1,data2,9,5]
print(data3,"\n")

# contoh penggunaan 
npc1 = ["Lord",99,"Suhu"]
npc2 = ["Turu",45,"Penghuni Inti bumi"]
npc3 = ["Lord",89,"penghuni isekai"]

DataNpc = [npc1,npc2,npc3]
print(DataNpc)
print(DataNpc[1],"\n")

# pakai for 
for PrintNpc in DataNpc:
    print(f"Nama  : {PrintNpc[0]}")
    print(f"level : {PrintNpc[1]}")
    print(f"type  : {PrintNpc[2]}")
    print()

# part terakhir
copy_data = DataNpc.copy()
print(copy_data,"\n")
npc1[0] = "Turu"

print(DataNpc)
print(copy_data)
