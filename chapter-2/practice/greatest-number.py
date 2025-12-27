#WAP to find the greatest of 3 numbers entered by the user.

a = int(input("enter the 1st num: "))
b = int(input("enter the 2nd num: "))
c = int(input("enter the 3rd num: "))
d = int(input("enter the 4th num: "))


if(a >= b and a >=c and a >= d):
    print("%d is greatest number" %a)
elif(b >= a and b >=c and b >= d ):
    print("%d is greatest number" %b)
elif(c >= a and c >= b and c >= d):
    print("%d is greatest number" %c)    
else:
    print("%d is greatest number" %d)    

