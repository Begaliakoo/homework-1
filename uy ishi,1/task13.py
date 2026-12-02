# 13. A soni berilgan. A ni tub son ekanligni aniqlang.(While)
A = int(input("A = "))

i = 2
tub = True

if A < 2:
    tub = False
else:
    while i < A:
        if A % i == 0:
            tub = False
        i += 1

if tub:
    print("Tub son")
else:
    print("NOT Tub")