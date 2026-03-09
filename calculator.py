def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2
 
def divide(n1, n2):
    return n1 / n2  


operations = {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide,
}

num1 = float(input("Enter the first Number : "))

while True:

    print("\nAvailable operations:")
    for symbol in operations:
        print(symbol)

    op = input("Pick an operation: ").strip()

    if op not in operations:
        print("Invalid operator")
        continue

    num2 = float(input("Enter the second Number : "))

    answer = operations[op](num1, num2)

    print(f"{num1} {op} {num2} = {answer}")

    choice = input(
        f"Type 'y' to continue with {answer}, or 'n' for new calculation: ").lower()

    if choice == "y":
        num1 = answer
    else:
        print("\n" * 20)
        num1 = float(input("Enter the first Number : "))


    
