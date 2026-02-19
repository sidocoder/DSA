t = int(input())


for _ in range(t):
    n, k = map(int, input(). split())
    arr = list(map(int, input().split()))
    arr.sort(reverse= True)
    for i in range(1,k + 1):
        arr[0] += arr[i]
        arr[i] = 0
    print(max(arr) - min(arr))
