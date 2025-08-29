#elif
marks=int(input("enter marks"))
if marks>=90:
    print("A grade")
elif marks>=80 and marks<90:
    print("B grade")
elif marks>=70 and marks<80:
    print("C grade")
elif marks>=60 and marks<70:
    print("D grade")
elif marks>=50 and marks>60:
    print("E grade")
else:
    print("fail")



#days using elif
day=int(input())
if day==1:
    print("monday")
elif day==2:
    print("tuesday")
elif day==3:
    print("wednesday")
elif day==4:
    print("thursday")
elif day==5:
    print("friday")
else:
    print("saturday")
