Python 3.6.8 (tags/v3.6.8:3c6b436a57, Dec 24 2018, 00:16:47) [MSC v.1916 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> int(5)
5
>>> int("Taruni")
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    int("Taruni")
ValueError: invalid literal for int() with base 10: 'Taruni'
>>> int(True)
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
4j
>>> 
