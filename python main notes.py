total= 35+3.5
print(type(total))
<class 'float'>
a=10
b=15
c=30
z=a+b+c
print(type(z))
<class 'int'>
a=3.5+3.9
print(type(a))
<class 'float'>
total=3.5-3.5
print(type(total))
<class 'float'>
print(total)
0.0
total=3.5-35
print(type(total))
<class 'float'>
print(total)
-31.5
r1=true+10
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    r1=true+10
NameError: name 'true' is not defined. Did you mean: 'True'?
a=true+10
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    a=true+10
NameError: name 'true' is not defined. Did you mean: 'True'?
print(true+10)
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    print(true+10)
NameError: name 'true' is not defined. Did you mean: 'True'?
total=true+true
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    total=true+true
NameError: name 'true' is not defined. Did you mean: 'True'?
total="true"+5
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    total="true"+5
TypeError: can only concatenate str (not "int") to str
>>> total=("true"+5)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    total=("true"+5)
TypeError: can only concatenate str (not "int") to str
>>> total= int(true+5)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    total= int(true+5)
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> total=True+5
>>> print(total)
6
>>> total=True-10
>>> print(total)
-9
>>> print(False+10)
10
>>> print(False-10)
-10
>>> [DEBUG ON]
>>> [DEBUG OFF]
>>> [DEBUG ON]
>>> [DEBUG OFF]
>>> 
>>> A="hello{},your name{},age{}"
>>> message=format("Hi","Sai",18)
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    message=format("Hi","Sai",18)
TypeError: format expected at most 2 arguments, got 3
>>> A="hello{},your name{},age{}"
>>> message=A. format("Hi","Sai",18)
>>> print(message)
helloHi,your nameSai,age18
>>> print("Above one is the second method of 'f' strings")
Above one is the second method of 'f' strings
>>> Name="Yashwanth"
>>> Age=18
>>> A=f" hello,my name is {name}
SyntaxError: unterminated f-string literal (detected at line 1)
>>> A=f" hello,my name is {name}"
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    A=f" hello,my name is {name}"
NameError: name 'name' is not defined. Did you mean: 'Name'?
>>> A= f" hello,my name is {name}
SyntaxError: unterminated f-string literal (detected at line 1)
A=(f" hello,my name is {name}")
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    A=(f" hello,my name is {name}")
NameError: name 'name' is not defined. Did you mean: 'Name'?
print(f" hello,my name is {}")
SyntaxError: f-string: valid expression required before '}'
print(f" hello,my name is {name}")
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    print(f" hello,my name is {name}")
NameError: name 'name' is not defined. Did you mean: 'Name'?
print("10"*5)
1010101010
a=("1,2,3")
print(a,type(a))
1,2,3 <class 'str'>
b=int
b=int(a)
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    b=int(a)
ValueError: invalid literal for int() with base 10: '1,2,3'
b=int (a)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    b=int (a)
ValueError: invalid literal for int() with base 10: '1,2,3'
a="123"
b=int(a)
print(b)
123
b=floot(a)
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    b=floot(a)
NameError: name 'floot' is not defined. Did you mean: 'float'?
b=float(a)
print(b)
123.0
b=bool(a)
print(b)
True
a=10
b=11
print(a+b)
print(a-b)
print(a*b)
print(a/b)
Class= 10
print(Class)
print(a*b)
a=6
b=5
print(a+b)
print(a-b)
print(a*b)
name=("Yashwanth")
print(name)
name=("Chakresh")
print(name)
name_of_the_student="Yashwanth"
age_of_the_student=18
section_of_the_student="ECE"
college_of_the_student="MRDTBU"
print(name_of_the_student)
print(age_of_the_student)
print(section_of_the_student)
print(college_of_the_student)
name="yashwanth"
print(name)
age=18
print(age)
a=("python")
print(a)
print(name_of_the_student,age_of_the_student,section_of_the_student,college_of_the_student,sep="\n")
a="yash"
b="wanth"
print(a,end=b)
college = input("college :")
name= input("name :")
college = input("college :")
#print("hello world")
#A=35+256j
#print(A)
a = "123.5"
print(float(a))
print(type (a))
a="123"
print(type(a))
b=complex(a)
print(b,type(b))
r = 2+3*4**2%5 
print(r)
r = 15**2%10
print(r)
r = 15**2/10
print(r)
r = 15**2
print(r)
r = 15**2/10
print(int(r))
print(float(r))
print(bool(r))
print(complex(r))
a=22.5+10j
print(complex(a))
name= input("name : ")
print(name)
# Python programmer
'''Python programmer
is very high level programming language '''



 





