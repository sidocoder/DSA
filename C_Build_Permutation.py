import math 
t = int(input())
for _ in range(t):
    n = int(input())
    p = [-1] * n

    i = n - 1
    while i >= 0:
        sq = int(math.isqrt(i))
        if sq * sq < i:
            sq += 1
        sq2 = sq * sq

        start = sq2 - i

        for j in range(start, i + 1):
            p[j] = sq2 - j

        i = start - 1

    print(*p)