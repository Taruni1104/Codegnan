''' This is a simple list example '''
my_list = [1, 2, 3, 4, 5]
print(my_list)

'''1. APPEND() Method: The append() method is used to add an element to the end of a list. It takes the element as an argument and adds it to the end of the list.'''
my_list.append(6)
print(my_list)

'''2. INSERT() Method: The insert() method is used to add an element at a specific index in a list. It takes the index and the element as arguments and adds the element at the specified index.'''
my_list.insert(0, 0)
print(my_list)

'''3. EXTEND() Method: The extend() method is used to add multiple elements to the end of a list. It takes an iterable (like another list) as an argument and adds all its elements to the end of the list.'''
my_list.extend([7, 8, 9])
print(my_list)

'''4. INDEX() Method: The index() method is used to find the index of the first occurrence of an element in a list. It takes the element as an argument and returns its index. If the element is not found, it raises a ValueError.'''
print(my_list.index(5))

'''5. COPY() Method: The copy() method is used to create a shallow copy of a list. It returns a new list that contains the same elements as the original list. '''
new_list = my_list.copy()
print(new_list)

'''6. COUNT() Method: The count() method is used to count the number of occurrences of an element in a list. It takes the element as an argument and returns the number of times it appears in the list.'''
print(my_list.count(5))

'''7. SORT() Method: The sort() method is used to sort the elements of a list in ascending order. It modifies the original list and does not return a new list.'''
my_list.sort()
print(my_list)

'''8. REVERSE() Method: The reverse() method is used to reverse the order of elements in a list. It modifies the original list and does not return a new list.'''
my_list.reverse()
print(my_list)

'''9. POP() Method: The pop() method is used to remove and return an element from a list at a specified index. If no index is specified, it removes and returns the last element of the list.'''
my_list.pop(0)
print(my_list)

'''10. REMOVE() Method: The remove() method is used to remove the first occurrence of a specified element from a list. It takes the element as an argument and removes it from the list. If the element is not found, it raises a ValueError.'''
my_list.remove(5)
print(my_list)

'''11. CLEAR() Method: The clear() method is used to remove all elements from a list. It modifies the original list and does not return a new list.'''
my_list.clear()
print(my_list)

'''12. LEN() Function: The len() function is used to get the number of elements in a list. It takes the list as an argument and returns the number of elements in it.'''
print(len(my_list))
