def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def floor_div(a, b):
    return a // b

def exponentiate(a, b):
    return a ** b

n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))

print(f"Addition: {add(n1, n2)}")
print(f"Multiplication: {multiply(n1, n2)}")
print(f"Division: {divide(n1, n2)}")
print(f"Floor Division: {floor_div(int(n1), int(n2))}")
print(f"Exponentiation: {exponentiate(n1, n2)}")