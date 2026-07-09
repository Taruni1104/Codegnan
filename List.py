Python 3.6.8 (tags/v3.6.8:3c6b436a57, Dec 24 2018, 00:16:47) [MSC v.1916 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> a = ["Hello", "a", "b", "c"]
>>> a.append("d")
>>> a
['Hello', 'a', 'b', 'c', 'd']
>>> a.extend("e", "f")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    a.extend("e", "f")
TypeError: extend() takes exactly one argument (2 given)
>>> a.extend(["e", "f"])
>>> a
['Hello', 'a', 'b', 'c', 'd', 'e', 'f']
>>> a.insert(3, "g")
>>> a
['Hello', 'a', 'b', 'g', 'c', 'd', 'e', 'f']
>>> b = a.copy()
>>> b
['Hello', 'a', 'b', 'g', 'c', 'd', 'e', 'f']
>>> b.count("a")
1
>>> b.sort()
>>> b
['Hello', 'a', 'b', 'c', 'd', 'e', 'f', 'g']
>>> b.reverse()
>>> b
['g', 'f', 'e', 'd', 'c', 'b', 'a', 'Hello']
>>> b.pop()
'Hello'
>>> b.remove("a")
>>> b
['g', 'f', 'e', 'd', 'c', 'b']
>>> b.clear()
>>> b
[]
>>> b.len()
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    b.len()
AttributeError: 'list' object has no attribute 'len'
>>> a.len()
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    a.len()
AttributeError: 'list' object has no attribute 'len'
>>> len(a)
8
>>> len(b)
0
>>> 
