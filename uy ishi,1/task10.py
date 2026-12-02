# 10. A, B va C sonlari berilgan. B soni, A va C ni o’rtasidami yoki yoq aniqlang.
A = int(input("A = "))
B = int(input("B = "))
C = int(input("C = "))

if A < B < C or C < B < A:
    print("True")
else:
    print("False")