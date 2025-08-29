#operator is a symbol which is used to perform operation
#1.arithmetic operators = +add -minus *mul %modulus /div //floordiv **power

a=int(input('enter a value'))
b=int(input('enter b value'))
sum=a+b
print('sum of {} and {}: {}'.format(a,b,sum))

sub=a-b
print('difference of {} and {}: {}'.format(a,b,sub))

mul=a*b
print('multiplication of {} and {}: {}'.format(a,b,mul))

div=a/b
print('division of {} and {}: {:.2f}'.format(a,b,div))

print('modulus of {} and {}: {}'.format(a,b,a%b))

print('floored quotient of {} and {}: {}'.format(a,b,a//b))

print('{} to the power of {} is: {}'.format(a,b,a**b))
