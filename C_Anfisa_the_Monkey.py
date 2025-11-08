k, a, b = map(int, input().split())
stg = input()

n = len(stg)
if b < n / k:
    print("No solution")
    exit()
if a > n / k:
    print("No solution")
    exit()

arr = []

for i in range(k):
    arr.append(a)

remain = n - (k * a)

for i in range(k):
    add = min(remain, b - a)  
    arr[i] += add
    remain -= add
    if remain == 0:
        break

idx = 0
for length in arr:
    print(stg[idx: idx + length])
    idx += length