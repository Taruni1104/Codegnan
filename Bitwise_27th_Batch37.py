a=10
b=4
c=a&b
bin(c)
bin(a)
bin(b)

'''
>>> bin(1)
'0b1'
>>> a= 5
>>> b= 4
>>> a|b
5
>>> bin(5)
'0b101'
>>> bin(4)
'0b100'
>>> a=5
>>> b=10
>>> a|b
15
>>> a&b
0
>>> b = 10
>>> ~b
-11
>>> a^b
15
'''

'''Binary AND operator(&) compares each bit of the first operand to the corresponding bit of the second operand.
 If both bits are 1, the corresponding result bit is set to 1. Otherwise, the corresponding result bit is set to 0.'''

'''Binary OR operator(|) compares each bit of the first operand to the corresponding bit of the second operand.
 If either bit is 1, the corresponding result bit is set to 1. Otherwise, the corresponding result bit is set to 0.'''

'''Binary not operator(~) is a unary operator that performs logical negation on each bit of the operand.
    It flips the bits, changing 1s to 0s and 0s to 1s.'''

'''Binary XOR operator(^) compares each bit of the first operand to the corresponding bit of the second operand.
 If the bits are the same, the corresponding result bit is set to 0. Otherwise, the corresponding result bit is set to 1.'''

'''Binary left shift operator(<<) shifts the bits of the first operand to the left by the number of positions specified 
   by the second operand.If the left shift operation results in a bit being shifted beyond the leftmost position, it is discarded. 
   The vacant positions on the right are filled with 0s.'''

'''Binary right shift operator(>>) shifts the bits of the first operand to the right by the number of positions specified
   by the second operand. If the right shift operation results in a bit being shifted beyond the rightmost position, it is discarded.'''

