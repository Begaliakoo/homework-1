# 12. A, B va C sonlari berilgan. Ulardan ikki eng katta sonlarni yig’indisini aniqlang.
A = int(input("A = "))
B = int(input("B = "))
C = int(input("C = "))

if A <= B and A <= C:
    natija = B + C
elif B <= A and B <= C:
    natija = A + C
else:
    natija = A + B

print("Ikki eng katta son yig'indisi:", natija)