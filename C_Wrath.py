n = int(input())
arr = list(map(int, input().split()))

# ans = [ 1 for _ in range(n)]
# for i in range(1,n):
#     if arr[i] > 0:
#         r = i - arr[i]
#         if r < 0:
#             for j in range(i):
#                 ans[j] = 0
#         else:
#             for j in range(i - arr[i], i):
#                 ans[j] = 0
# print(sum(ans))

diff = [0] * (n + 1)   

for i in range(n):
    if arr[i] > 0:
        l = i - arr[i]
        if l < 0:
            l = 0
        r = i - 1
        
        if l <= r:
            diff[l] -= 1
            diff[r + 1] += 1

ans = [1] * n
cur = 0
for i in range(n):
    cur += diff[i]
    if cur < 0:
        ans[i] = 0
print(sum(ans))
