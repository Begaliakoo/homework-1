# 9. A, B va C sonlari berilgan. A < B < C shartimizga to’g’ri keladimi yoki yoqmi
# aniqlang.
A = int(input("A = "))
B = int(input("B = "))
C = int(input("C = "))

if A < B and B < C:
    print("True")
else:
    print("False")