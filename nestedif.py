#write a program to accept name and 3 subjects marks of a student and print the result as passed or failde
name=input()
sub1=int(input("enter suject1 marks"))
sub2=int(input("enter suject2 marks"))
sub3=int(input("enter suject3 marks"))
per=(sub1+sub2+sub3)/3
if per>=40:
    if sub1>=40 and sub2>=40 and sub3>=40:
        print("pass")
    else:
        print("fail")
else:
    print("fail")
        
