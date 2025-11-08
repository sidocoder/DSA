# strg = input()
# n = len(strg)

# summ = 0
# arr = []
# count_v = 0
# count_o = 0
# num = 0
# for char in strg:  
#     if char == 'v':
#         count_v += 1
#         if count_v > 2:
#             count_o = 0        
#             num = count_o 
#             arr.append(num)
#     if char == 'o':
#         num = count_v - 1
#         count_o += 1
#         count_v = 0


s = input().strip()

prefix_w = [0] * len(s)

for i in range(1, len(s)):
    prefix_w[i] = prefix_w[i - 1]
    if s[i] == 'v' and s[i - 1] == 'v':
        prefix_w[i] += 1

total_w = prefix_w[-1]
ans = 0

for i in range(len(s)):
    if s[i] == 'o':
        left_w = prefix_w[i]
        right_w = total_w - prefix_w[i]
        ans += left_w * right_w

print(ans)
