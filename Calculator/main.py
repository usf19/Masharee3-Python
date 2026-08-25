num1 = input("Enter the first number: ")
p = input()
num2 = input("Enter the second number: ")

def g(x, y):
    return x + y
def t(x, y):
    return x - y
def d(x, y):
    return x * y
def q(x, y):
    return x / y

if p == "+":
    print(g(num1, num2))
elif p == "-":
    print(t(num1, num2))
elif p == "*":
    print(d(num1, num2))
elif p == "/":
    print(q(num1, num2))