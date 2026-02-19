t = int(input())
Maximum = 10000  

for _ in range(t):
    a, b = map(int, input().split())
    
    win = [False] * (Maximum + 1)
    
    for i in range(1, Maximum + 1):
        w = False
        if i >= a and not win[i-a]:
            w = True
        if i >= b and not win[i-b]:
            w = True
        win[i] = w
    
    for i in range(1, Maximum + 1):
        if not win[i]:
            print(i)
            break
