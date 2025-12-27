#search if the word "learning" exists in the file or not.

# word = "learning"
# with open(r"D:\apna collage python\chapter-7\practice1\Q2.txt","r") as f:
#     data = f.read()
#     if(data.find(word) != -1):
#         print("found")
#     else:
#         print("not found")    


#this question solve in function
def check_for_word():
    word = "learning"
    with open(r"D:\apna collage python\chapter-7\practice1\Q2.txt","r") as f:
        data = f.read()
        if(data.find(word) != -1):
            print("found")
        else:
            print("not found")

check_for_word()        
