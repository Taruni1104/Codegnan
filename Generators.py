#generators
#list comprehension:
#[expr for vr in collection/range]:
'''a=[i for i in range(16)]
print(a)
print(type(a))'''


#(expr for var in collection/range)
'''a=(i for i in range(16))
print(a)
print(*a)
print(type(a))'''


'''b=list(a)
print(b)'''

#print(tuple(a))
'''print(set(a))'''



'''a,b=(int(x) for x in input("enter the values").split(","))
def check(a,b):
     while a<b:
         yield a
         a=a+1
         yield a
print(*check(a,b))

output:
enter the values2,5
2 3 3 4 4 5'''


'''a,b=(int(x) for x in input("enter the values").split(","))
def check(a,b):
     while a<b:
         a=a+1
         yield a
print(*check(a,b))

output: enter the values2,9
3 4 5 6 7 8 9'''


'''a,b=(int(x) for x in input("enter the values").split(","))
def check(a,b):
     while a<b:
         a=a+1
         return a
print(check(a,b))

output:
enter the values2,6
3'''


'''a,b=(int(x) for x in input("enter the values").split(","))
def check(a,b):
     while a<b:
         a=a+1
     return a
print(check(a,b))

output: enter the values2,8
8'''



#yield vs return:
'''def mygen():
    return "python"
    return "java"
    return "DSA"
print(mygen())'''


'''def mygen():
    return("python", "java", "DSA")
print(mygen())'''


'''def mygen():
    return("python", "java", "DSA")
print(*mygen())'''


'''def mygen():
    yield "python"
    yield "java"
    yield "DSA"
print(*mygen())'''



