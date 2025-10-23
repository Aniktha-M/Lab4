def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    # To handle division by zero
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def main():
    a = 12
    b = 5

    print(f"Numbers: a = {a}, b = {b}")
    print("Addition:", add(a, b))
    print("Subtraction:", subtract(a, b))
    print("Multiplication:", multiply(a, b))
    print("Division:", divide(a, b))

if __name__ == "__main__":
    main()
