# ambil input dari user 

print("Part 1")

name = input("Masukan Name : ")
umur = input("Masukan umur : ")
score = input("Score : ")
PastiInfoNi = input("Pasti info ni? (0,1) : ")

# print normal 

print("\nHai",name," type :",type(name))
print("Umur :",umur," type :",type(umur))
print("Score :",score," type :",type(score))
print("Pasti Info Ni :",PastiInfoNi," type :",type(PastiInfoNi),"\n")


# bagian yang di casting ke tipe masing masing 

print("Part 2")

name = input("Masukan Name : ")
umur = int(input("Masukan umur : "))
score = float(input("Score : "))
PastiInfoNi = bool(int(input("Pasti info ni? (0,1) : ")))

# print setelah di casting

print("\nHai",name," type :",type(name))
print("Umur :",umur," type :",type(umur))
print("Score :",score," type :",type(score))
print("Pasti Info Ni :",PastiInfoNi," type :",type(PastiInfoNi),"\n")







