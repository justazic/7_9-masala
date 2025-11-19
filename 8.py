f1 = input("1-fayl kiriting: ")
f2 = input("Yaratiladigan fayl kiriting: ")

with open(f1) as f:
    arr = f.readlines()

with open(f2, "w") as w:
    w.write(arr[0])
    w.write(arr[-1])