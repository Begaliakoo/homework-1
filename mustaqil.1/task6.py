## 6. 3 xonali son raqamlarini ajratish
### 📝 Shart
# 3 xonali son berilgan.
# Uning yuzlar, o‘nlar va birlar xonasidagi raqamlarni chiqaring.

a = int(input("3 xonali son kiriting"))

yuzlar = (a // 100)

onlar = (a // 100) % 10

birlar = (a % 10)

print("yuzlar xonasi",yuzlar)
print("onlar xonasi",onlar)
print("birlar xonasi",birlar)