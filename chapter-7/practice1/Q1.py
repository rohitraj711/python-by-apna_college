#Q1--> create a new file "Q1.txt" using python. Add the following data in it:
# Hi everyone
# we are learning I/O
# using Java.
# i like programming in Java.


with open(r"D:\apna collage python\chapter-7\practice1\Q1.txt","w") as f:
    data=f.write("Hi everyone\nwe are learning I/O\nusing Java.\ni like programming in Java.")