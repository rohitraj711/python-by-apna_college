#Wap to check if a list contains a palindrome of elements. (hint: use copy() method)

list1 = [1, "abc", "abc", 1]

copy_list1  = list1.copy()
copy_list1.reverse()

if(copy_list1  == list1):
    print("this is palindrome")
else:
    print("this in not palindrome")    

