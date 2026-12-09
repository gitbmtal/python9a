not1=int(input("1. sınav notunu giriniz:"))
not2=int(input("2. sınav notunu giriniz:"))
ort=(not1+not2)/2
if ort<50:
    print("karne notunuz 1 kaldınız")
else:
    print("karne notunuz 1 den büyük geçtiniz")