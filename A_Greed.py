n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

all = sum(a)
def find(arr):
    res = []
    count = 0
    while count < 2:
        num = max(arr)
        res.append(num)
        arr.remove(num)
        count += 1
    return res

num = sum(find(b))
if num >= all:
    print('YES')
else:
    print('NO')