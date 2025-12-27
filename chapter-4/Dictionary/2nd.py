info = {
    "age" : 18,
    "is_adult" : True,
    "marks" : 89.5,
    "name" : "rohit",
    "subjects" : ["python", "java", "c"],
    "topics" : ("dict", "set"),

}
info["name"] = "Rahul"
info["surname"] = "Raj"

print(type(info))
print(info)

print(info["age"])
print(info["name"])
print(info["subjects"])