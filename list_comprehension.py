#List comprehension:

'''#List comprehension is a concise way to create lists in Python. It allows you to generate a new list by applying an expression to each item in an existing
iterable (like a list, tuple, or string) and optionally filtering items based on a condition.'''
#syntax of list comprehension: [expression for item in iterable if condition]

'''a=["codegnan","python","course"]
b=[]
for i in a:
    b.append(i.upper())
print(b)'''


'''
a=["codegnan","python","course"]
b=[i.upper() for i in a]
print(b)'''


'''a=["vja","hyd","vzg"]
b=[i.capitalize() for i in a]
print(b)'''


'''a=[1,2,3,5,6,8,12,13]
b=[i*i for i in a]
b=[i**2 for i in a]
b=[pow(i,2) for i in a]
print(b)'''



'''b=[i for i in range(16) if i%2==0]
a=[i for i in range(16) if i%2!=0]
print(b)
print(a)'''



'''
a=[i**2 for i in range(21) if i%2==0]
a=[i*i for i in range(21) if i%2==0]
a=[pow(i,2) for i in range(21) if i%2==0]
print(a)'''



'''a=["apple","banana","grapes","mango","kiwi","dragon","berry"]
b=[i for i in a if i.count("a")!=0]
c=[i for i in a if "a" not in i]
print(c)
print(b)'''


#range 31- odd *5 and even *2
'''a=[i**2 for i in range(31) if i%2==0]
b=[i**5 for i in range(31) if i%2!=0]
print(a)
print(b)'''


#range 31- odd *5 and even *2 parallel in single 
'''c=[i**2 if i%2==0 else i*5 for i in range(31)]
print(c)'''


#desired output: [6,6,6,6,6]
'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(len(a))]
d=[a[i]+b[i] for i in range(5)]
print(d)
print(c)'''


'''
#desired output: [4,4,4,4,4]
a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(len(a))]
d=[a[i]+b[i] for i in range(5)]
print(d)
print(c)'''






