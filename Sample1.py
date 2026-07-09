a= [9,1,5,2,8,4,6,3,7,0]
a_first= a[:-5]
a_last = a[5:10]
a_first.reverse()
a_last.reverse()
a_first.sort()
a_last.sort()
output = a_first + a_last
print(output)