import math
#a=int(input("enter a side value"))
#b=int(input("enter b side value"))
#c=int(input("enter c side value"))
# for printing all the 3 variables in single line
a,b,c=map(int,input().split())
s=(a+b+c)/2
p=s*(s-a)*(s-b)*(s-c)
area=math.sqrt(a)
print('{:.2f}'.format(area))
print('area is',area)
