num = int(input("Enter a number: "))

def is_prime(num):
    if num <= 1:
        return False
    else:
        for i in range(2, num):
            if num % i == 0:
                return False
                break
        else:
            return True
        

