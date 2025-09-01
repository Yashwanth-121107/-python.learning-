'''# addition.py
# approach-1 example
def Info(a,b):
    c=a+b
    d=a-b
    e=a*b
    f=a/b
    g=a//b
    h=a**b
    i=a%b
    print("sum of Two values is ",c) 
    print("difference of Two values is ",d) 
    print("product of Two values is ",e) 
    print("division of Two values is ",f) 
    print("remainder of Two values is ",g)
    print("power of Two values is ",h)
    print("percentage of Two values is ",i)
Info(5,6)
# Main program to call function 
# Reading input 
x=int(input("Enter 1st value :"))
y=int(input("Enter 2nd value :"))

# Function calling
Info(x,y)
# multiplication.py
# approach-2 example
def data(z,x):
    q=z*x
    return q
x=int(input("Enter 1st number :"))
y=int(input("Enter 2nd number :"))
p=data(x,y)
print(p)

# return statement
# main program to call function
# reading input 

def approach():
    a = int(input("Enter a number :"))
    b = int(input("Enter a number :"))
    c = a*b
    d = a+b
    e = a-b
    f = a/b
    g = a//b
    h = a%b
    i = a**b
    print("product of ({},{}) is={}".format(a,b,c))
    print("sum of ({},{}) is={}".format(a,b,d))
    print("difference of ({},{}) is={}".format(a,b,e))
    print("division of ({},{}) is={}".format(a,b,f))
    print("decimal of ({},{}) is={}".format(a,b,g))
    print("remainder of ({},{}) is={}".format(a,b,h))
    print("power of ({},{}) is={}".format(a,b,i))
approach()    
def approach():
    a = int(input("Enter a number :"))
    b = int(input("Enter a number :"))
    c = a*b
    d = a+b
    e = a-b
    f = a/b
    g = a//b
    h = a%b
    i = a**b
    if b==0:
        print("division is not possible")
    else:
        print("but division is possible in f")    
    print("product of ({},{}) is={}".format(a,b,c))
    print("sum of ({},{}) is={}".format(a,b,d))
    print("difference of ({},{}) is={}".format(a,b,e))
    print("division of ({},{}) is={}".format(a,b,f))
    print("decimal of ({},{}) is={}".format(a,b,g))
    print("remainder of ({},{}) is={}".format(a,b,h))
    print("power of ({},{}) is={}".format(a,b,i))
approach()  
def approach():
    a = float(input("Enter a number :"))
    b = float(input("Enter a number :"))
    c = a*b
    d = a+b
    e = a-b
    f = a/b
    g = a//b
    h = a%b
    i = a**b
    return("product of ({},{}) is ={}\n"
           "sum of ({},{}) is={}\n"
            "difference of ({},{}) is={}\n"
            "decimal of ({},{}) is={}\n"
            ).format(a,b,c,a,b,d,a,b,e,a,b,f)  
print(approach())  '''
 # Approach 4.py
def port(a,b):
    c=a+b
    print("sum of ({},{}) is = {}".format(a,b,c))
a = float(input("Enter a number :"))
b = float(input("Enter a number :"))    
port(a,b)

          

