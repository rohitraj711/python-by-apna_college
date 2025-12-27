# nested dictionaries

student ={
    "name" : "rohit",
    "subject" :{
        "chem" : 98,
        "math" : 97,
        "phy" : 95,
    }
}
print(type(student))
print(student)
print(student["subject"])
print(student["subject"]["phy"])