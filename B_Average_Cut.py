t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    avg = sum(a) // n
    count = 0
    for i in range (n):
        if a[i] > avg:
            count +=1
    print(count)
