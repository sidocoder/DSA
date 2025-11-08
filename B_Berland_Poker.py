import math

t = int(input())
for _ in range(t):
    n, m, k = map(int, input().split())
    cardperplayers = n // k
    max_m = min(cardperplayers, m)
    reamian_m = m - max_m
    max_palyer = math.ceil(reamian_m / (k - 1))
    point = max_m - max_palyer
    print(point)
