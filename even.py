def evenodd(n):
    if n%2==0:
        print("even")
    else:
        print("odd")
x=int(input("enter a number :"))      
evenodd(x)  
def factorial(n):
    n=int(input("enter an number "))
    fact=1
    while n>0:
        fact=fact*n
        n=n-1
        print("factorial :",fact)
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*1
        return fact
factorial(5)