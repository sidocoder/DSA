def check(arr, k, target):
    matches = []
    for idx, num in enumerate(arr):
        if num + k == target:
            matches.append(idx)
    return matches if matches else False



t = int(input())

for _ in range(t):
    n, T = map(int, input().split())
    a = list(map(int, input().split()))

    res = [0 for i in range(n)]
    visited = [False for i in range(n)]

    for i in range(n):
        if not visited[i]:
            lists = check(a, a[i], T)
            if lists:
                res[i] = 1
                for j in lists:
                    visited[j] = True
                visited[i] = True
    print(*res)




t = int(input()) 

for _ in range(t):
    n, T = map(int, input().split())
    a = list(map(int, input().split()))

    res = [0] * n    
    half_T_count = 0    

    for i in range(n):
        if 2 * a[i] == T:   
            res[i] = half_T_count % 2
            half_T_count += 1
        elif a[i] * 2 < T:
            res[i] = 0     
        else:
            res[i] = 1       

    print(*res)
