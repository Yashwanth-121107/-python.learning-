def factorial(n):
    if n==0 or n==1:                        # BASE CASE
        return n
    else:                                        # RECURSIVE CASE
         return n*factorial(n-1)
print(factorial(5))                                         # OUTPUT  

def fibonacci(n):
    if n==0:                      # BASE CASE
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
print(fibonacci(6))                                  # OUTPUT: 8