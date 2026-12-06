choice = int
while choice != 0:
    # menu, reading the choice and calculations (indented by 4 spaces)
    print("=== CALCULATOR ===")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("0. Exit")
    # Read the choice and print it
    choice = int(input("choose:"))
    if choice == 1 or choice == 2 or choice == 3 or choice == 4:
        a = float(input("First number: "))
        b = float(input("Second number: "))
        if choice == 1:
            print("Result:", a + b)
        elif choice == 2:
            print("Result:", a - b)
        elif choice == 3:
            print("Result:", a * b)
        elif choice == 4:
            if b!=0:
                print("Result:", a / b)
            else:
                print("can't divide by zero!")
        print ()
    else:
        print ("Unknown option")