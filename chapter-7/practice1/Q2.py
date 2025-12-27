#WAF that replace all occurrences of "java" with "python" in above file.

with open(r"D:\apna collage python\chapter-7\practice1\Q2.txt","r") as f:
    data=f.read()

new_data=data.replace("Java","Python")   
print(new_data) 


with open(r"D:\apna collage python\chapter-7\practice1\Q2.txt","w") as f:
    f.write(new_data)
