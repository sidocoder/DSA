n = int(input())

arr = []

for i in range(1, n + 1, 2):
    arr.append(i)

for i in range(n - 2, 0, -2):
    arr.append(i)


    
for num in arr:
    l = (n - num) // 2
    line = l * "*" + "D" * num + l *"*"
    print(line)

