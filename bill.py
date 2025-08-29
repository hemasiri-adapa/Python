#write a program to calculate and print the electricity bill of a given customer the charge as follows
#unit                                         charge/unit
#upto 199                                       1.20
#200 and above but less than 400                 1.50
#400 and aboe < 600                              1.80
#600 and above                                   2.00
#if the bill exceeds 400rs then a surcharge of 15% will be charged
#if the bill is < 400 then a minimum surcharge amount should be 100rs


units=int(input("enter the units"))
if units<=199:
    bill=units*1.20
elif units>=200 and units<400:
    bill=units*1.50
elif units>=200 and units<400:
    bill=units*1.80
else :
    bill=units*2.00
if bill>400:
    surcharge=bill*(15/100)
else:
    surcharge=100

total=bill+surcharge
print(total)









    
