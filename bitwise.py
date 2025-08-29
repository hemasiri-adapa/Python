#bitwise operator
#and  ----> &
#or  ----> |
#xor ----> ^
#leftshift ----> <<<
#rightshift ----> >>>
#negation ----> ~
#applied on bits only i.e, binary
# bits    &   |    ^
# 00      0    0    0
#01       0    1    1
#10       0    1    1
#11       1    1    0
print(12&9)
print(12|9)
print(12^9)


#to get binary number
print(bin(10))


#to shift the rightside
print(10<<1)

#to shift the leftside
print(10>>2)

#negation
x=12
print(~x) #-(12+1)=13
v=-10
print(~v) #-(-10+1)=9

