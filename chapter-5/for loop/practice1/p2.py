#search for number x in this tuple using loop:
#(1,4,9,16,25,36,49,64,81,100)

tup = (1,4,9,16,25,36,49,64,81,100)
x=36
idx =0
for ele in tup:
    if (ele == x):
        print("print found at idx",idx)
    idx=idx+1


