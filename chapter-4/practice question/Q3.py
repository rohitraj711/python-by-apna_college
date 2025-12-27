# dict={}

# dict.update({"hindi" : 83,"math" : 50, "sanskrit" : 72})

# print(dict)

marks = {}

x = int(input("enter phy marks : " ))
marks.update({"phy" : x})

y = int(input("enter math marks : " ))
marks.update({"math" : y})

z = int(input("enter chem marks : " ))
marks.update({"chem" : z})

print(marks)