import sys as s

ERROR = "AssersionError:"

len = s.argv.__len__()
if (len > 2):
    print(ERROR, "more than one argument is provided.")
    exit()

if (len == 2):
    value = 0
    try:
        value = int(s.argv[1])
        if (value % 2 != 0):
            print("I'm Odd.")
        else:
            print("I'm Even.")
    except:
        print(ERROR, "argument is not an integer.")


# print(s.argv, len)