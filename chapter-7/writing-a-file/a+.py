f = open("D:\\apna collage python\\chapter-7\\writing-a-file\\a+.txt" , "a+")

f.write("going to hostel\nafter going to library for reading")
f.seek(0)
print(f.read())
f.close()