n = int(input())
arr = list(map(int, input().split()))

set_1 = []
set_2 = []
set_3 = []

def productis_negative(arr):
    prod = 1
    for i in range(len(arr)):
        prod *= arr[i]
    if prod > 0:
        return False
    return True

neg = []
pos = []

for i in range(n):
    if arr[i] < 0:
        neg.append(arr[i])
    elif arr[i] > 0:
        pos.append(arr[i])
    else:
        set_3.append(arr[i])   

set_1.append(neg.pop())

if len(neg) % 2 == 1:
    set_3.append(neg.pop())    
    
set_2 = pos + neg

print(len(set_1), *set_1)
print(len(set_2), *set_2)
print(len(set_3), *set_3)
