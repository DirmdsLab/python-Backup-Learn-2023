print("Konversi Suhu")

InputSuhu = input("Masukan Suhu Dalam C : ")

# hasil dalam celcius 
celcius = float(InputSuhu)
print("Celcius    : ",InputSuhu)

# hasil dalam reamur
reamur = 4/5 * celcius
print("Reamur     : ",reamur)

# hasil dalam fahrenheat 
fahrenheat = 9/5*celcius+32
print("Fahrenheat : ",fahrenheat)

# hasil dalam kelvin 
kelvin = celcius+273
print("Kelvin     : ",kelvin)