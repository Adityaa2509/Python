def fact(n):
    if(n < 0):
        print("Factorial does not exists for negative numebr")
        exit(0)
    if n == 0 or n == 1:
        return 1
    
    return n * fact(n-1)


print(fact(6))