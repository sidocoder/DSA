def EvenNums( num):
    print(num)
    if num == 2:
        return num
    else:
        return EvenNums(num-2)
    
    
  
  
EvenNums(8)
def factorial_recursive(n):
    print(n)
    if n == 0:
        return 1
    else:
        return n * factorial_recursive(n)
factorial_recursive(10)