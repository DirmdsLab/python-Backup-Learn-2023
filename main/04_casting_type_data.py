# int
print("Ubah Int ke float,string dan bool")
x = 10
print("Nilai x =",x,"                 || type data :",type(x))
float_x = float(x)
print("Hasil Int ke Float  :",float_x,"   || type data :",type(float_x))
str_x = str(x)
print("Hasil Int ke String :",str_x,"     || type data :",type(str_x))
bool_x = bool(x)
print("Hasil Int ke Bool   :",bool_x,"   || type data :",type(bool_x),"\n") # kalau 0 bakal false

# float
print("Ubah float ke int,string dan bool")
x = 5.9
print("Nilai x =",x,"                || type data :",type(x))
int_x = int(x)
print("Hasil Float ke Int    :",int_x,"    || type data :",type(int_x))
str_x = str(x)
print("Hasil Float ke String :",str_x,"  || type data :",type(str_x))
bool_x = bool(x)
print("Hasil Float ke Bool   :",bool_x," || type data :",type(bool_x),"\n")

# String
print("Ubah String ke Int,Float dan bool")
x = "7"
print("Nilai x            :",x,"         || type data :",type(x))
int_x = int(x)
print("Hasil str ke int   :",int_x,"         || type data :",type(int_x))
float_x = float(x)
print("Hasil str ke float :",float_x,"       || type data :",type(float_x))
bool_x = bool(x)
print("Hasil str ke bool  :",bool_x,"      || type data :",type(bool_x))
print("Note : kalau str nya berupa huruf bakal eror")