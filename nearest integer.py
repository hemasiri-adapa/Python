##nearest number

import math
x = float(input())
prev_value = int(x)-1
next_value = int(x)+1
prev_dis = x - prev_value
next_dis = next_value - x
if (prev_dis > next_dis):
    print(next_value)
else:
    print(prev_value)
