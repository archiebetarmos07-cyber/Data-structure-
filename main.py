def print_result(a, b, result, operation):
    print(f"\nResult of {operation}:")
    print(f"Decimal: {result}")
    print(f"Binary : {bin(result)}")
    print("-" * 30)

def main():
    print("Bitwise Operation Demonstrator\n")
    
    while True:
        print("Choose a bitwise operation:")
        print("1. AND (&)")
        print("2. OR (|)")
        print("3. XOR (^)")
        print("4. NOT (~)")
        print("5. Left Shift (<<)")
        print("6. Right Shift (>>)")
        print("0. Exit")

        choice = input("Enter your choice (0-6): ")

        if choice == '0':
            print("Exiting the program.")
            break

        if choice in ['1', '2', '3', '5', '6']:
            try:
                a = int(input("Enter first integer (a): "))
                b = int(input("Enter second integer (b): "))
            except ValueError:
                print("Invalid input. Please enter integers.")
                continue

            if choice == '1':
                result = a & b
                print_result(a, b, result, f"{a} & {b}")
            elif choice == '2':
                result = a | b
                print_result(a, b, result, f"{a} | {b}")
            elif choice == '3':
                result = a ^ b
                print_result(a, b, result, f"{a} ^ {b}")
            elif choice == '5':
                result = a << b
                print_result(a, b, result, f"{a} << {b}")
            elif choice == '6':
                result = a >> b
                print_result(a, b, result, f"{a} >> {b}")

        elif choice == '4':
            try:
                a = int(input("Enter integer (a): "))
            except ValueError:
                print("Invalid input. Please enter an integer.")
                continue

            result = ~a
            print(f"\nResult of ~{a}:")
            print(f"Decimal: {result}")
            print(f"Binary : {bin(result)}")
            print("-" * 30)

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
