x = True
y = False

print("==== not ====")
print(x)
print("---- not")
z = not x
print(z)


print("\n==== or ====")
print(x," :",x," =",x or x)
print(x," :",y,"=",x or y)
print(y,":",x," =",y or x)
print(y,":",y,"=",y or y)

print("\n==== and ====")
print(x," :",x," =",x and x)
print(x," :",y,"=",x and y)
print(y,":",x," =",y and x)
print(y,":",y,"=",y and y)

print("\n==== xor ====")
print(x," :",x," =",x ^ x)
print(x," :",y,"=",x ^ y)
print(y,":",x," =",y ^ x)
print(y,":",y,"=",y ^ y)