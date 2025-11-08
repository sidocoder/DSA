MOD = 998244353

t = int(input())
ns = [int(input()) for _ in range(t)]
max_n = max(ns)

fact = [1] * (max_n + 1)
for i in range(1, max_n + 1):
    fact[i] = fact[i - 1] * i % MOD

for n in ns:
    if n % 2 == 1:
        print(0)
    else:
        m = n // 2
        print(fact[m] * fact[m] % MOD)
