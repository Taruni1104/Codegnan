''' String data type can be defined using single quotes, double quotes, or triple quotes '''

a = "Taruni"
type(a)

a1 = 'Taruni'
type(a1)

a2 = '''Taruni'''
type(a2)

''' Integer data type can be defined using int() function or by directly assigning a value'''
b = 1
type(b)

''' Float data type can be defined using float() function or by directly assigning a value'''
c = 1.20
type(c)

''' Boolean data type can be defined using True or False keywords'''
d = True
type(d)

d1 = False
type(d1)

''' Imaginary number should only be written with j or J, not with i or I.'''
e = 1j + 5
type(e)


''' Type conversion can be done using int(), float(), str(), bool(), complex() functions '''

''' int(True)
1
>>> int(False)
0
>>> int(3j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int(3j)
TypeError: can't convert complex to int
>>> int(3.888)
3
>>> str(9)
'9'
>>> str(3j)
'3j'
>>> str(True)
'True'
>>> str(9.89)
'9.89'
>>> bool(True)
True
>>> bool(3j)
True
>>> bool(9)
True
>>> bool(9.89)
True
>>> bool("Taruni")
True
>>> complex(9.89)
(9.89+0j)
>>> complex("Taruni")
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    complex("Taruni")
ValueError: complex() arg is a malformed string
>>> complex(9)
(9+0j)
>>> complex(True)
(1+0j)
>>> complex(4j)
4j    '''

''' Summary of data type conversion is 
 int can be converted to float, str, bool, complex;
 float can be converted to int, str, bool, complex; 
 str can be converted to bool, complex; 
 bool can be converted to int, float, str, complex; 
 complex can be converted to str. '''


''' Operators can be classified into 7 types: 
    1. Arithmetic operators: +, -, *, /, %, **, //
    2. Comparison operators: ==, !=, >, <, >=, <=
    3. Assignment operators: =, +=, -=, *=, /=, %=, **=, //=
    4. Logical operators: and, or, not
    5. Bitwise operators: &, |, ^, ~, <<, >>
    6. Identity operators: is, is not
    7. Membership operators: in, not in'''

''' #Arithmetic Operators
>>> a = 8; b = 4
>>> print(a-b)
4
>>> print(a+b)
12
>>> print(a**b)
4096
>>> print(a*b)
32
>>> print(a//b)
2
>>> print(a/b)
2.0
>>> print(a%b)
0  '''

''' #Assignment Operators
>>> a = 2; b = 4
>>> b+=a
>>> b
6
>>> b-=4
>>> b
2
>>> b//=5
>>> b
0'''

''' #Comparision
>>> a = 10; b = 20
>>> a<=b
True
>>> a>=b
False
>>> a<b
True
>>> a>b
False
>>> a==b
False
>>> a=b
>>> a
20
>>> a!=b
False '''

''' #Logical Operators
>>> a = 10; b = 20
>>> a and b
20
>>> a or b
10
>>> not a
False'''

''' Membership Operators
>>> a = [1, 2, 3, 4, 5]
>>> 3 in a
True
>>> 6 in a
False
>>> 6 not in a
True

For strings:
a = "Taruni"
>>> "a" in a
True
>>> "z" in a
False
>>> "z" not in a
True'''

'''adress of a '''