tempconvert=lambda c: 1.8*c+32
print("Temp in F.heat=",tempconvert(32))
x=int(input("Number of a :"))
y=int(input("Number of b :"))
convert=lambda a,b: a+b
print("The sum of A and B =",convert(x,y))
convert=lambda a,b: a-b
print("The difference of A and B =",convert(x,y))
convert=lambda a,b: a*b
print("The multiply of A and B =",convert(x,y))
convert=lambda a,b: a/b
print("The divide of A and B =",convert(x,y))
convert=lambda a,b: a**b
print("The power of A and B =",convert(x,y))
convert=lambda a,b: a>b
print("The greater of A and B =",convert(x,y))
convert=lambda a,b: a<b
print("The lesser of A and B =",convert(x,y))
convert=lambda a: a%2==0
print("The  of A  =",convert(x))
convert=lambda b: b%2==0
print("The  of B  =",convert(y))


