n, v = map(int, input().split())


if v >= n - 1:
    print(n - 1)
else:
    money = v 
    need = n - v
    for i in range(1, need):
        money += i + 1
    print(money)



