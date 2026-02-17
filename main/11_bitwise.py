print("Bitwise\n")

x = 10
y = 7

print(5*"=","OR",5*"=")
print(format(x,'08b'),"=",x)
print(format(y,'08b'),"=",y)
print(8*"-","OR")
print(format((x|y),'08b'),"=",x|y,"\n")

print(5*"=","AND",5*"=")
print(format(x,'08b'),"=",x)
print(format(y,'08b'),"=",y)
print(8*"-","AND")
print(format((x&y),'08b'),"=",x&y,"\n")

print(5*"=","XOR",5*"=")
print(format(x,'08b'),"=",x)
print(format(y,'08b'),"=",y)
print(8*"-","XOR")
print(format((x^y),'08b'),"=",x^y,"\n")

print(5*"=","NOT",5*"=")
print(format(x,'08b'),"=",x)
print(8*"-","NOT")
print(format((~x),'08b'),"=",~x,"\n")

print(5*"=","<<",5*"=")
print(format(x,'08b'),"=",x)
print(8*"-","<<","1")
print(format((x << 1),'08b'),"=",x << 1,"\n")

print(5*"=",">>",5*"=")
print(format(x,'08b'),"=",x)
print(8*"-",">>","1")
print(format((x >> 1),'08b'),"=",x >> 1,"\n")