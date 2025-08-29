import math
a,b,c = map(int,input.split())
s = (a+b+c)/2
result = (s*(s-a)*(s-b)*(s-c))**(1/2)
print(result)
