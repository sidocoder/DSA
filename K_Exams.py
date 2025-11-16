n, k = map(int, input().split())
cur = 2 * n
leftov = k - cur
print(n - leftov if n-leftov > 0 else 0)
