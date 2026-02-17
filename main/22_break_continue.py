print("Break And Continue\n")

# bagian break 
Total = 0
while True :
    Total += 1
    print(f"Pengulangan ke {Total}")
    if Total == 10 :
        break
print()

# bagian continue 
Total = 0
while Total < 10 :
    Total += 1
    if Total == 5 :
        continue
    print(f"Wiiiii ke {Total}")