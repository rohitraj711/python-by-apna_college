#from a file containing numbers separated by comma, print the count of even numbers.

# with open(r"D:\apna collage python\chapter-7\practice1\Q5.txt","r") as f:
#     data = f.read()
#     print(data)

#     num = ""
#     for i in range(len(data)):
#         if(data[i] == ","):
#             print(int(num))
#             num = ""
#         else:
#             num += data[i]


# 2nd method
count = 0
with open(r"D:\apna collage python\chapter-7\practice1\Q5.txt","r") as f:
    data = f.read()

    nums=data.split(",")
    for val in nums:
        if(int(val) % 2 ==0):
            count += 1

print(count)


         
                

