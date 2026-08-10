#math module:
'''import math
print(math.pi)
print(math.pi*4)
print(math.sqrt(2))
print(math.log(2))
print(math.tan(45))
print(math.cos(60))
print(math.sin(30))
print(math.pow(2,4))
print(math.ceil(6.8))
print(math.floor(3.1123456))'''


#from:
'''from math import pi,sqrt,log,tan
print(pi)
print(sqrt(4))
print(log(6))
print(tan(45))'''


#paths:
'''import sys
print(sys.version)
print(sys.path)'''


#os module:
'''import os
print(os.path)
#print(os.getcwd())
#print(os.listdir())
print(os.chdir("C:\\Users\\tarun\\Downloads"))
print(os.listdir())'''


#Random module:
'''It is used to generate random numbers in python, randint function is used and this function is defined in random module.'''

'''import random
a=random.sample(range(10,40),5)
print(a)'''


#randint():
'''import random
a=random.randint(50,60)
print(a)'''

#choice():
'''import random
a=[30,40,50,60,70]
b=random.choice(a)
print(b)'''


#roll of dice:
import random
while True:
    int(input("Enter the roll of dice: "))
    a=random.randint(1,6)
    print(a)
    b= input("Enter option yes for continue and option no to end: ")
    if b=="yes":
          continue
    elif b=="no":
            break
    else:
       print("invalid option")
       
    



























