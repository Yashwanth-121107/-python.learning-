Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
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
a = "123.5"
print(float(a))
print(type (a))
age=18
age.replace("18","98")
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    age.replace("18","98")
AttributeError: 'int' object has no attribute 'replace'
a="yashwanth"
a[0:3]
'yas'
a[0:10]
'yashwanth'
print(a[0:5])
yashw
print(a[0:2])
ya
print(a[0:])
yashwanth
print(len(a))
9
b=poiuytrewqasdfghjkllmn bvcxzaqwertyuiopoiuytrewqasdfghjklkjhgfdsazxcvbnmnbvcxz
SyntaxError: invalid syntax
b=poiuytrewqqasdfghjklkjhgfdsaaaqwertyuiopoiuytrewqasdfghjkllkjhgfdsazxcvvvghnmklpoiuytrewqasdfghjk
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    b=poiuytrewqqasdfghjklkjhgfdsaaaqwertyuiopoiuytrewqasdfghjkllkjhgfdsazxcvvvghnmklpoiuytrewqasdfghjk
NameError: name 'poiuytrewqqasdfghjklkjhgfdsaaaqwertyuiopoiuytrewqasdfghjkllkjhgfdsazxcvvvghnmklpoiuytrewqasdfghjk' is not defined
b=poiuytrewqwertyuiop
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    b=poiuytrewqwertyuiop
NameError: name 'poiuytrewqwertyuiop' is not defined
b="poiuytrewertyuiopoiuytrewasdfghjkljhgfdsawertyui"
print(len(b))
48
print(a[-1:-5])

a="yashwanth"
print(a[-1:-5])

a="unnihc"
print(a[-1:-3])

print(a[:-1])
unnih
a="yashwanth"
print(a[:-8])
y
print(a[:-3])
yashwa
a=12345
print(rev(a))
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    print(rev(a))
NameError: name 'rev' is not defined
a=12345
b=54321
print(b)
54321
print(b(a))
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    print(b(a))
TypeError: 'int' object is not callable
a=12345
print(a[:-1])
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    print(a[:-1])
TypeError: 'int' object is not subscriptable
a="12345"
print(a[:-1])
1234
print(a[54321])
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    print(a[54321])
IndexError: string index out of range
print(a[5])
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    print(a[5])
IndexError: string index out of range
a="12345"
print(a[:5])
12345
print(a:[-5])
SyntaxError: invalid syntax
print(a[:-5])

print(a[-1:-5])

a="12345"
print(a[4]+a[3]+a[2]+a[1]+a[0])
54321


