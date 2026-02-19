import math

n = int(input())

triangles = set()
k = 1
while True:
    t = k * (k + 1) // 2
    if t > n:
        break
    triangles.add(t)
    k += 1

found = False
for t in triangles:
    if n - t in triangles:
        found = True
        break

print("YES" if found else "NO")
