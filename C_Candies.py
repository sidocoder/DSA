t = int(input())

for _ in range(t):
    n = int(input())
    
    if n % 2 == 0:
        print(-1)
        continue
    
    ops = []
    
    while n > 1:
        x1 = (n + 1) // 2   
        x2 = (n - 1) // 2  
        
        if x2 >= 1 and (x2 % 2 == 1 or x2 == 1):
            ops.append(2)
            n = x2
        else:
            ops.append(1)
            n = x1
    
    ops.reverse()
    
    print(len(ops))
    print(*ops)
