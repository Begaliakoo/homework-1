n = int(input("n: "))


yigindi = 0
for i in range(1,n+1):
    cnt = 0
    for j in range(1,i + 1):
        cnt = cnt * 10 + 1
    print(cnt)
    yigindi += cnt

print(yigindi)