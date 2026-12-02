## 9. A, B, C qiymatlarini almashtirish

### 📝 Shart

# A, B va C sonlari berilgan.
# A → B, B → C, C → A ko‘rinishida almashtiring.

a = int(input("a sonni kiriting:"))

b = int(input("b sonni kiriting:"))

c = int(input("c sonni kiriting:"))

temp = a
a = b
b = c
c = temp

print("sonlar",a,b,c)