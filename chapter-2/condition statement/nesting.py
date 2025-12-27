#1
age = 18
has_voter_id = True

if age >= 18:
    if has_voter_id:
        print("You can vote.\n")
    else:
        print("You need a voter ID to vote.")
else:
    print("You are too young to vote.")


#2
marks = 85

if marks >= 60:
    print("Passed")
    if marks >= 90:
        print("Excellent!")
    elif marks >= 75:
        print("Very Good!")
    else:
        print("Good.")
else:
    print("Failed")


#3
age = 95

if(age >= 18):
    if(age >= 80):
        print("cannot drive")
    else:
        print("can drive")
else:
    print("canot drive")            