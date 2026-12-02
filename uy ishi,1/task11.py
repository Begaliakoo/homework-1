# 11. A, B va C sonlari berilgan. Ulardan nechtasi musbat ekanligni aniqlang.

A = int(input("A = "))
B = int(input("B = "))
C = int(input("C = "))

cnt = 0

if A > 0:
    cnt += 1

if B > 0:
    cnt += 1

if C > 0:
    cnt += 1

print("Musbat sonlar soni:", cnt)