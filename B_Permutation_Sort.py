t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))


    is_sorted = True
    for i in range(n):
        if arr[i] != i + 1:
            is_sorted = False
            break

    if is_sorted:
        print(0)

    elif arr[0] == 1 or arr[n - 1] == n:
        print(1)
        

    elif arr[0] == n and arr[n - 1] == 1:
        print(3)

    else:
        print(2)

