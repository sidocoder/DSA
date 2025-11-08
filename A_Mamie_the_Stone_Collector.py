n = int(input())
strg = input().strip()

if all(char == '-' for char in strg):
    print(0)
elif all(char == "+" for char in strg):
    print(n)
else:
    if strg[0] == "-":
        count = 1
        for char in strg:
            if char == "-":
                count -=1
            else:
                count+=1
        print(count)
    else:
        count =0
        for char in strg:
            if char == "+":
                count +=1
            else:
                count -=1
        print(count)



