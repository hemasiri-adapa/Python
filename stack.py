#STACK--->list-->array : last inserted element is at top and first inserted elemeny is at bottom
#deletion occurs/starts only at top
#LIFO(last in first out) and FILO(first in last of)
#only one end is open for insertion(push) and deletion(pop)
#we have to use append() for push
#we have to use pop() for pop
#stack overflow is the peak element
l = []
n = 6
m = [10,20,30]
for i in range (len(m)):
    if len(m) < n:
        l.append(m[i])
        print(l)
    else:
        print("stack is full")
        break
