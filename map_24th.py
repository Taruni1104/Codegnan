
#max()- built in function:
'''print(max(10,8,3,7,1))'''

#min()-builin function for min value:
'''print(min(2,5,8,1))'''

#sum()- built in function for sum of numbers:
'''a=3,4,5,6,7,8,9
print(sum(a))'''

#Map():each object from a collection and forms a new collection:
'''a=[2,3,4,5,6,7,8,9,10]
b=[5,8,9,10,56,87,2,4,9]
c=list(map(max,a,b))
print(c)
c=list(map(min,a,b))
print(c)'''


#runtime in max(),min(),sum(),map():
'''a=input(data1)
b=input(data2)
print(a+b)'''

#string taken so it concatinate
'''a,b=input("enter the values:").split(",")
print(a+b)'''


#string concatinate:
'''a,b=[x for x in input("enter the values:").split(",")]
print(a+b)'''


#string concatinate:
'''a,b=map(str,input("enter the values").split(","))
print(a+b)'''


'''a=int(input())
b=int(input())
print(a+b)'''


'''a,b=[int(x) for x in input().split(",")]
print(a+b) #error'''


#run time input int value using map:
'''a,b=map(int,input("enter the values").split(","))
print(a+b)'''


#list run time:
'''a=list(map(int,input("enter the values:").split(",")))
print(a)
print(type(a))'''


#tuple:
'''a=tuple(map(int,input("enter the values:").split(",")))
print(a)
print(type(a))'''


#set:
'''a=set(map(int,input("enter the values:").split(",")))
print(a)
print(type(a))'''


#different data types in a single input:
'''a=list(map(eval,input("enter the values:").split(",")))
print(a)
print(type(a))'''


#Dictionary:
'''a=input("enter key and values:")
b=dict(i.split(":") for i in a.split(","))
print(b)'''

#marks-analysis report:
'''a=int(input("enter no of students:"))
b=input("enter student name and marks out of 100")
c=   dict(i.split(":") for i in b.split(","))

print("marks report of students:")
print(f"Total no.of students: {a}")
print("Heighest marks:" max(c.values()))
print("lowest marks:" min(c.values()))
print("total marks of all students:" sum(c.values()))
print("average marks percentage of students is:" c.values()/a *100'''


