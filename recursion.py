#1
def fun(n):
    if n==10:
        return
    print(n)
    fun(n+1)
fun(1)



print()
#2
def fun(n):
    if n>10:
        return
    print(n)
    fun(n+2)
fun(1)


print()
#3
def fun(n):
    if n==11:
        return
    print(n)
    fun(n+1)
fun(1)


print()
#4
def fun(table,start,stop):
    if start>stop:
        return
    print(table,"X",start,"=",table*start)
    fun(table,start+1,stop)
fun(3,1,10)
