t = int(input())

for _ in range(t):
    n = int(input())
    x = input().strip()

    a = []
    b = []
    broken = False   

    for c in x:
        if not broken:
            if c == '2':
                a.append('1')
                b.append('1')
            elif c == '1':
                a.append('1')
                b.append('0')
                broken = True
            else:  
                a.append('0')
                b.append('0')
        else:
            if c == '2':
                a.append('0')
                b.append('2')
            elif c == '1':
                a.append('0')
                b.append('1')
            else:
                a.append('0')
                b.append('0')

    print("".join(a))
    print("".join(b))
