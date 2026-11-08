valid = False
while not valid:
    try:
        n = int(input("enter a number"))
        valid = True
    except ValueError:
        print("please enter a valid number")
    else:
        print("bye")