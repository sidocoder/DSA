t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
    
    count = 0
    
    for i in range(n):
        if arr[i] == i + 1:
            count += 1
    print((count + 1) // 2)