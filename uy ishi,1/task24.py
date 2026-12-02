# 24. X va Y sonlari berilgan. Ular shaxmat doskasi koordinatalari (X va Y , 1-8 oraliqda). (1, 1) koordinatani qora katak deb olsak, X va Y qaysi rangdagi

x = int(input("X koordinatani kiriting (1-8): "))
y = int(input("Y koordinatani kiriting (1-8): "))

if (x + y) % 2 == 0:
    print("Qora katak")
else:
    print("Oq katak")
