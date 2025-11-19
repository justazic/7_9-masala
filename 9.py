f1 = input("Fayl 1: ")
f2 = input("Fayl 2: ")

try:
    with open(f1) as fayl:
        qatorlar = fayl.readlines()
    mavjud = f1
    yangi = f2
except:
    with open(f2) as fayl:
        qatorlar = fayl.readlines()
    mavjud = f2
    yangi = f1

with open(yangi, "w") as f:
    f.write(qatorlar[0])
    f.write(qatorlar[-1])
