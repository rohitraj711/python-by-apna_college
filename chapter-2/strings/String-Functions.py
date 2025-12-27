str = "i am from studying python from ApnaCollege"

#-->str.endswith("")

print(str.endswith("ege"))  #True kyuki ege se khtm hoti h
print(str.endswith("app"))  #False kyuki last me app nhi h

#-->str.capitalize()

print(str.capitalize()) #eska kaam last wala leter ko capital karna hota h 
 
str = str.capitalize() #hum original string ko modify kar diye
print(str)


# -->st.replace(old,new)

print(str.replace("python" , "javascript"))

#-->str.find(word)

print(str.find("o"))
print(str.find("from"))
print(str.find("Q"))

#str.count("am") -->kitna baar word/letter aa rha usko count

print(str.count("from"))
print(str.count("o"))

#split()
text = "apple,banana,mango"
print(text.split(","))

#find()

text = "hello world"
print(text.find("world"))
print(text.find("python")) 


# join()
fruits = ["apple", "banana", "mango"]
print(" - ".join(fruits)) 
