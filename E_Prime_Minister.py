n = int(input())
arr = list(map(int, input().split()))
alice = arr[0]
tot = sum(arr)
res = [1]
par = 1
for i, x in enumerate(arr[1:]):
    if x <= arr[0]//2:
        alice += x
        par += 1
        res .append(i + 2)
if alice > tot // 2:
    print(par)
    print(*res)
else:
    print(0)