def display_menu():  
    print("Bitwise Operations Menu:")  
    print("1. Bitwise AND (&)")  
    print("2. Bitwise OR (|)")  
    print("3. Bitwise XOR (^)")  
    print("4. Bitwise NOT (~)")  
    print("5. Left Shift (<<)")  
    print("6. Right Shift (>>)")  
    print("7. Quit")  
  
def get_user_choice():  
    while True:  
        choice = input("Enter your choice (1-7): ")  
        if choice.isdigit() and 1 <= int(choice) <= 7:  
            return int(choice)  
        print("Invalid choice. Please try again.")  
  
def get_user_input(prompt):  
    while True:  
        try:  
            return int(input(prompt))  
        except ValueError:  
            print("Invalid input. Please enter a decimal number.")  
  
def perform_bitwise_operation(choice, num1, num2=None):  
    if choice == 1:    
        result = num1 & num2  
        operation = "&"  
    elif choice == 2:    
        result = num1 | num2  
        operation = "|"  
    elif choice == 3:    
        result = num1 ^ num2  
        operation = "^"  
    elif choice == 4:    
        result = ~num1  
        operation = "~"  
    elif choice == 5:    
        result = num1 << num2  
        operation = "<<"  
    elif choice == 6:    
        result = num1 >> num2  
        operation = ">>"  
  
    return result, operation  
  
def display_results(num1, num2, result, operation, choice):  
    if choice == 4:    
        print("Bitwise NOT of", num1, "is", result)  
        print("Binary:", bin(num1)[2:], "~ =", bin(result)[3:])  
    elif choice in [5, 6]:    
        print(num1, operation, num2, "=", result)  
        print("Binary:", bin(num1)[2:], operation, num2, "=", bin(result)[2:])  
    else:  
        print(num1, operation, num2, "=", result)  
        print("Binary:", bin(num1)[2:], operation, bin(num2)[2:], "=", bin(result)[2:])  
  
def main():  
    while True:  
        display_menu()  
        choice = get_user_choice()  
        if choice == 7:  
            break  
  
        if choice == 4:    
            num1 = get_user_input("Enter a decimal number: ")  
            result, operation = perform_bitwise_operation(choice, num1)  
            display_results(num1, None, result, operation, choice)  
        elif choice in [5, 6]:    
            num1 = get_user_input("Enter a decimal number: ")  
            num2 = get_user_input("Enter the shift amount: ")  
            result, operation = perform_bitwise_operation(choice, num1, num2)  
            display_results(num1, num2, result, operation, choice)  
        else:  
            num1 = get_user_input("Enter the first decimal number: ")  
            num2 = get_user_input("Enter the second decimal number: ")  
            result, operation = perform_bitwise_operation(choice, num1, num2)  
            display_results(num1, num2, result, operation, choice)  
  
if __name__ == "__main__":  
    main()