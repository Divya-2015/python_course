a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
def add(a, b):
    res = a + b
    return res

def multiplication(a, b):
    res = a * b
    return res

def sub(a, b):
    res = a - b
    return res

def divide(a, b):
    try:
        res = a / b
    except ZeroDivisionError:
        print("You cannot divide by zero")
    return res

res_add = add(a, b)
res_multiplication = multiplication(a, b)
res_sub = sub(a, b)
res_divide = divide(a, b)

print(res_add)
print(res_multiplication)
print(res_sub)
print(res_divide)