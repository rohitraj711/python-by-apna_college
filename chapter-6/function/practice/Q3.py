#WAF to find the factorial of n. (n is the parameter)

def cal_fact(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    print(fact)

# cal_fact(int(input("enter the number: ")))
cal_fact(5)


#***using for loop***
# n = int(input("Enter the number: "))
# fact = 1
# for i in range(1,n+1):
#     fact = fact * i

# print(fact)

#******using while loop*****
# n = int(input("Enter the number: "))
# fact = 1
# i=1
# while i<=n:
#     fact = fact * i 
#     i = i + 1
# print(fact)    


