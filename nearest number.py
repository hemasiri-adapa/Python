import math
x = float(input())
low = math.floor(x)
high = math.ceil(x)
if(x - low < high - x):
    print(math.floor(x))
else:
    print(math.ceil(x))
