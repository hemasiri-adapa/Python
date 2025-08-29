#strings and characters are same in python there is no chracters in python



v = "technicalhub"
print(v.upper())
print(v.lower())
g=sorted(v)
print(g)
print(v.split())
print(len(v))
print(v[5])
print(v.count('c'))
print(v.find('te'))


print()
#string concatenation
s1 = 'tech'
s2 = 'nology'
print(s1+s2)
print(s1*3)
print()


#task
num = ["34", "55", "33", "98"]
for i in range(len(num)):
    num[i] = int(num[i])
    #num[i] += 1
    #print(f"Checking {num[i]}")
    n = num[i]
    if n == 0 or n == 1:
        print(n, "is not a prime number")
    elif n > 1:
        for j in range(2, n):
            if (n % j) == 0:
                print(n, "is not a prime number")
                print(j, "times", n // j, "is", n)
                break
        else:
            print(n, "is a prime number")



            
