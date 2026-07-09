''' A dictionary is a collection which is unordered, changeable and indexed. 
    In Python dictionaries are written with curly brackets, and they have keys and values.
    Syntax: a={key1:value1,key2:value2,key3:value3}'''

'''example: a={""name":"John","age":30,"city":"New York"}'''

'''TYPE OF DICTIONARY METHODS:
1. KEYS() Method: The keys() method returns a view object that displays a list of all the keys in the dictionary.'''
'''EXAMPLE a.keys() will return dict_keys(['name', 'age', 'city'])'''

'''2. VALUES() Method: The values() method returns a view object that displays a list of all the values in the dictionary.'''
'''EXAMPLE a.values() will return dict_values(['John', 30, 'New York'])'''

'''3. ITEMS() Method: The items() method returns a view object that displays a list of a dictionary'''
'''EXAMPLE a.items() will return dict_items([('name', 'John'), ('age', 30), ('city', 'New York')])'''

'''4. UPDATE() Method: The update() method updates the dictionary with the specified key-value pairs. If the key already exists, its value will be updated; if the key does not exist, a new key-value pair will be added.'''
'''EXAMPLE a.update({"name": "Alice"}) will update the value of the "name" key to "Alice".'''

'''5. SETDEFAULT() Method: The setdefault() method returns the value of a specified key. If the key does not exist, it inserts the key with a specified value.'''
'''EXAMPLE a.setdefault("name", "Alice") will return the value of the "name" key if it exists, otherwise it will insert the key with the value "Alice".'''

'''6. POP() Method: The pop() method removes the specified key and returns the corresponding value. If the key does not exist, it raises a KeyError.'''
'''EXAMPLE a.pop("name") will remove the "name" key and return its value.'''

'''7. POPITEM() Method: The popitem() method removes and returns the last inserted key-value pair as a tuple. If the dictionary is empty, it raises a KeyError.'''
'''EXAMPLE a.popitem() will remove and return the last inserted key-value pair.'''

'''8. CLEAR() Method: The clear() method removes all items from the dictionary.'''
'''Example: a.clear() will remove all key-value pairs from the dictionary.'''

'''9. COPY() Method: The copy() method returns a shallow copy of the dictionary.'''
'''Example: new_dict = a.copy() will create a shallow copy of the dictionary a.'''

'''10. LEN() Method: The len() method returns the number of items (key-value pairs) in the dictionary.'''
'''Example: len(a) will return the number of key-value pairs in the dictionary a.'''

'''11. GET() Method: The get() method returns the value of a specified key. If the key does not exist, it returns None (or a specified default value).'''
'''Example: a.get("name") will return the value of the "name" key if it exists, otherwise it will return None.'''

'''12. DEL Keyword: The del keyword is used to remove a specified key-value pair from the dictionary.'''
'''Example: del a["name"] will remove the "name" key and its corresponding value from the dictionary a.'''

'''13. IN Keyword: The in keyword is used to check if a specified key exists in the dictionary. It returns True if the key exists, otherwise it returns False.'''
'''Example: "name" in a will return True if the "name" key exists in the dictionary a, otherwise it will return False.'''

'''Type of declaration of dictionary:'''
'''1. Using curly braces: a = {"name": "John", "age": 30, "city": "New York"}'''
'''2. Using the dict() constructor: a = dict(name="John", age=30, city="New York")'''
'''3. Using a list of tuples: a = dict([("name", "John"), ("age", 30), ("city", "New York")])'''
'''4. Using a list of lists: a = dict([["name", "John"], ["age", 30], ["city", "New York"]])'''
'''5. Using a list of dictionaries: a = dict([{"name": "John"}, {"age": 30}, {"city": "New York"}])'''
'''6. Using a dictionary comprehension: a = {k: v for k, v in [("name", "John"), ("age", 30), ("city", "New York")]}'''