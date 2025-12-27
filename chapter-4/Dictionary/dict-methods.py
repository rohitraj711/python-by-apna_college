student ={
    "name" : "rohit",
    "subject" :{
        "chem" : 98,
        "math" : 97,
        "phy" : 95,
    }
}
print(student.keys())# .keys()
print(list(student.keys()))

print(student.values())# .values()


print(list(student.items()))# .items()

pairs = list(student.items())
print(pairs[0])

print(student.get("subject")) # .get("key")

student.update({"city" : "patna","name" : "Rahul", "age" : 19})
print(student)
