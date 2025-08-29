L = list(map(int,input().split()))
for i in range(len(L)):         # i = 4
    for j in range(len(L)-i-1):      # j = 4-1-1
        if L[j] > L[j+1]:            #2(9) > 3(0)
            x = L[j]                  # x = 9
            L[j] = L[j+1]             # 2()= 3(0)
            L[j+1] = x                 #3() = x
print(L)
