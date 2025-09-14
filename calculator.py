# calculator.py
def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: division by zero"
    return a / b

def modulo(a, b):
    if b == 0:
        return "Error: division by zero"
    return a % b

# Example usage with user input
if __name__ == "__main__":
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))

    print("Addition:", addition(a, b))
    print("Subtraction:", subtraction(a, b))
    print("Multiplication:", multiplication(a, b))
    print("Division:", division(a, b))
    print("Modulo:", modulo(a, b))

