s = input()
t = input()

if s[-1] != t[-1]:
    print(len(s) + len(t))
elif s == t:
    print(0)
else:
    n = len(s)
    m = len(t)
    tar = min(n,m)

    ans = 0
    for i in range(-1, -tar - 1, -1):
        if s[i] == t[i]:
            ans += 1
        else:
            break

    print((n + m) - (2 * ans))

        
