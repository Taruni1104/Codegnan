Python 3.6.8 (tags/v3.6.8:3c6b436a57, Dec 24 2018, 00:16:47) [MSC v.1916 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> a = {"Name": "Taruni", "City": "Tuni", "Age": 23}
>>> a.keys()
dict_keys(['Name', 'City', 'Age'])
>>> a.items()
dict_items([('Name', 'Taruni'), ('City', 'Tuni'), ('Age', 23)])
>>> a.values()
dict_values(['Taruni', 'Tuni', 23])
>>> a.update({"Institute": "Codegnan"})
>>> a
{'Name': 'Taruni', 'City': 'Tuni', 'Age': 23, 'Institute': 'Codegnan'}
>>> a.setdefault("Working", "yes")
'yes'
>>> a
{'Name': 'Taruni', 'City': 'Tuni', 'Age': 23, 'Institute': 'Codegnan', 'Working': 'yes'}
>>> a.pop()
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 arguments, got 0
>>> a.pop("Working")
'yes'
>>> a
{'Name': 'Taruni', 'City': 'Tuni', 'Age': 23, 'Institute': 'Codegnan'}
>>> a.popitem["Institute"]
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    a.popitem["Institute"]
TypeError: 'builtin_function_or_method' object is not subscriptable
>>> a.popitem["Institute"]
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    a.popitem["Institute"]
TypeError: 'builtin_function_or_method' object is not subscriptable
>>> a.popitem("Institute")
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    a.popitem("Institute")
TypeError: popitem() takes no arguments (1 given)
>>> a.popitem()
('Institute', 'Codegnan')
>>> a
{'Name': 'Taruni', 'City': 'Tuni', 'Age': 23}
>>> a.get("City")
'Tuni'
>>> a["Name"]
'Taruni'
>>> b.copy(a)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    b.copy(a)
NameError: name 'b' is not defined
>>> a.copy(b)
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    a.copy(b)
NameError: name 'b' is not defined
>>> a.copy()
{'Name': 'Taruni', 'City': 'Tuni', 'Age': 23}
>>> a.clear()
>>> a
{}
>>> 
