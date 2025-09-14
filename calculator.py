# calculator.py
def addition(a, b):
    return a + b 
def substaction(a, b):
    return a - b
def multiplication(a, b):
    return a * b
def devison(a, b):
    if b == 0:
        return "Error: divison by zero"
    return a / b
def modulo(a, b):
    if b == 0:
        return "Error: divison by zero"
    return a % b
# Example usage
if __name__ == "__main__":
    print("Addition 5 + 3 =", addition(5,3))
    print("Subtraction 10 - 4 =", subtraction(10,4))
    print("Multiplication 6 * 7 =", multiplication(6,7))
    print("Division 10 / 2 =", division(10,2)) 
    print("Modulo 10 % 3 =", modulo(10,3))
