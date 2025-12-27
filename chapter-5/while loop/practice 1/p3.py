#print the multiplication table of a number n.

n = int(input("Enter the number: "))

i = 1
while i <= 10:
    print("%d x %d = %d" % (n, i, n * i))
    i += 1
