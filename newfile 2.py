# ==============================
# COS202 MATHEMATICAL CALCULATOR
# ==============================

while True:

    print("\n========== MATHEMATICAL CALCULATOR ==========")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Power (**)")
    print("7. Clear")
    print("8. OFF")

    choice = input("Select an option (1-8): ")

    if choice == "8":
        print("Calculator Closed.")
        break

    elif choice == "7":
        print("\n" * 50)
        continue

    elif choice in ["1", "2", "3", "4", "5", "6"]:

        num1 = float(input("Enter First Number: "))
        num2 = float(input("Enter Second Number: "))

        if choice == "1":
            print("Answer =", num1 + num2)

        elif choice == "2":
            print("Answer =", num1 - num2)

        elif choice == "3":
            print("Answer =", num1 * num2)

        elif choice == "4":
            if num2 == 0:
                print("Division by zero is not allowed.")
            else:
                print("Answer =", num1 / num2)

        elif choice == "5":
            if num2 == 0:
                print("Cannot perform modulus by zero.")
            else:
                print("Answer =", num1 % num2)

        elif choice == "6":
            print("Answer =", num1 ** num2)

    else:
        print("Invalid Option!")