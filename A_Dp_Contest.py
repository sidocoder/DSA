def is_palindrome(s):
    return s == s[::-1]

s = input()
if is_palindrome(s):
    print(s)

else:
    print(s + s[::-1])