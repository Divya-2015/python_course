try:
    a = int(input("enter a number"))
    b = int(input("enter a number"))
    res = a/b
except ValueError:
    print("please enter a valid number")
except ZeroDivisionError:
    print("you cannot divide by zero")
else:
    print(res)