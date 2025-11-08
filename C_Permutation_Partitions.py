n, k = map(int, input().split())
a = list(map(int, input().split()))

def find(arr, k):
    res = []
    temp = arr[:]
    for _ in range(k):
        num = max(temp)
        idx = arr.index(num)
        res.append(idx)
        temp.remove(num)
    return res


result = find(a,k)
add = 0
for i in result:
    add += a[i]

result.sort()
permutation = 1
for i in range(len(result)-1):
    permutation *= (result[i+1] - result[i])

print(add, permutation)
