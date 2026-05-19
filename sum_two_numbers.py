def add(a, b):
    return a + b

def main():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    result = add(a, b)
    print(f"Sum: {result}")

if __name__ == "__main__":
    main()
