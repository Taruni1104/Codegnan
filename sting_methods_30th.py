Python 3.6.8 (tags/v3.6.8:3c6b436a57, Dec 24 2018, 00:16:47) [MSC v.1916 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> a="Haii Taruni"
>>> a.count("a")
2
>>> a= "Name\n Clg\n Year\n percentage\t Mail"
>>> b= "Name:Taruni\n Clg: Raghu\n Year: 2025\n percentage: 74\t Mail:Taruni@gmail.com"
>>> print("b")
b
>>> print(b)
Name:Taruni
 Clg: Raghu
 Year: 2025
 percentage: 74	 Mail:Taruni@gmail.com
>>> a= "taruni"
>>> a.capitalise()
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    a.capitalise()
AttributeError: 'str' object has no attribute 'capitalise'
>>> a.capitalize()
'Taruni'
>>> a.lower()
'taruni'
>>> a.upper()
'TARUNI'
>>> a="taruni how are you"
>>> a.tittle()
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    a.tittle()
AttributeError: 'str' object has no attribute 'tittle'
>>> a.title()
'Taruni How Are You'
>>> a="Taruni"
>>> a.isupper()
False
>>> a.islower()
False
>>> a.isdigit()
False
>>> a.isalnum()
True
>>> a.alpha()
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    a.alpha()
AttributeError: 'str' object has no attribute 'alpha'
>>> a.isalpha()
True
>>> B= "Taruni11"
>>> B.isalnum()
True
>>> a= "Hello Taruni"
>>> a.startswith("H")
True
>>> a.endswith("i")
True
>>> a="               Taruni               "
>>> a.strip()
'Taruni'
>>> a.lstrip()
'Taruni               '
>>> a.rstrip()
'               Taruni'
>>> a.split()
['Taruni']
>>> a= "Taruni Sudha VenkateswaraRao"
>>> a.split()
['Taruni', 'Sudha', 'VenkateswaraRao']
>>> a= "Tarunisagoodgirl"
>>> a.join()
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    a.join()
TypeError: join() takes exactly one argument (0 given)
>>> " ".join(a)
'T a r u n i s a g o o d g i r l'
>>> a= "Taruni","is","a","goodgirl"
>>> " ".join(a)
'Taruni is a goodgirl'
>>> a="taruni"
>>> b="adari"
>>> print((a+b).tittle())
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    print((a+b).tittle())
AttributeError: 'str' object has no attribute 'tittle'
>>> print((a+" "+b.title()))
taruni Adari
>>> print((a+" "+b).title())
Taruni Adari
>>> print(a+b)
taruniadari
>>> print((a+ " " + b).Capital())
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    print((a+ " " + b).Capital())
AttributeError: 'str' object has no attribute 'Capital'
>>> print(a.Capital()+ " " + b)
Traceback (most recent call last):
  File "<pyshell#46>", line 1, in <module>
    print(a.Capital()+ " " + b)
AttributeError: 'str' object has no attribute 'Capital'
>>> 
>>> a=10
>>> b=20
>>> print(f"Multiplication of the numbers is {a}*{b}")
Multiplication of the numbers is 10*20
>>> c=a*b
>>> print(f"Multiplication of the numbers is {c}")
Multiplication of the numbers is 200
>>> print(f"{a}*{b}:",a*b)
10*20: 200
>>> print(f{a*b})
SyntaxError: invalid syntax
>>> print(f"{a*b}")
200
>>> 
