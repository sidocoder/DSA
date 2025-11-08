def trial_division_simple(n: int) -> list[int]:    
    factorization: list[int] = []
    d = 2
    while d * d <= n:
        while n % d == 0:            
            factorization.append(d)
            n //= d
        d += 1
    if n > 1:
       factorization.append(n)
    return factorization

n = int(input())
count = 1
for i in range(1,n):
    if len(set(trial_division_simple(i))) == 2:
        count += 1
print(count)