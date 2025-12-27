#WAF to print the elements of a list in a single line. (list is the parameter)

heroes = ["motu","patlu","bheem","saktiman","desri"]
# print(heroes[0], end=" ")

def print_list(list):
    for item in list:
        print(item,end=" ")

print_list(heroes)
