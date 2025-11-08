n = int(input())
arr = list(map(int, input().strip().split()))

b = []
arr.append(0)
for i in range(n):
    num = arr[i] + arr[i + 1]
    b.append(num)

print(*b)