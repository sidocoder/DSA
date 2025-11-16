# s = ""
countopen = 0
countclose = 0

for i in range(4):
    inp = int(input())
    if i== 0:
        countopen +=  2 * inp
    elif i == 1:
        countopen += inp
        countclose += inp
    elif i == 2:
        countopen += inp
        countclose += inp
    else:
        countclose += 2 * inp
if countclose == countopen:
    print(1)
else:
    print(0)


# stack = []

# valid = True
# for char in s:
#     if char == "(":
#         stack.append("(")
#     elif stack and char == ")":
#         stack.pop()
#     else:
#         valid = False

# if not valid:
#     print(0)
# else:
#     print(1)
    
