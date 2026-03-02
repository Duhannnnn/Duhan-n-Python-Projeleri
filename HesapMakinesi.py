x = int(input("İlk sayıyı gir "))
y = (input("İşareti gir "))
z = int(input("İkinci sayıyı gir "))

if y == "+":
    print(x+z)
elif y == "-":
    print(x-z)
elif y == "*":
    print(x*z)
elif y == "/":
    if z != 0:
        print(x/z)
    else:
        print("geçersiz hamle ")