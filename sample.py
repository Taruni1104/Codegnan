a= [9,1,5,2,8,4,6,3,7,0]
mid = len(a) // 2
a_first= a[:mid]
a_last = a[mid:]
output = sorted(a_last, reverse=True) + sorted(a_first, reverse=True)
print(output)

'''a= [9,1,5,2,8,4,6,3,7,0]
   mid = len(a) // 2
   a_first= a[:mid]
   a_last = a[mid:]
   a_first.reverse()
   a_last.reverse()
   a_first.sort()
   a_last.sort()
    output = a_last + a_first'''