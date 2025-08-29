#L = list(map(int,input().split()))
#for i in range (len(L)):
 #   for j in range(i,len(L)):
 #       if L[i]>L[j]:
  #          L[i],L[j] = L[j],L[i]
#print(L)







L = list(map(int,input().split()))
for i in range (len(L)):
    minimum = L[i]
    index = i
    for j in range(i,len(L)):
        if minimum > L[j]:
            index = j
            minimum = L[j]
    L[i],L[index] = L[index],L[i]
print(L)
