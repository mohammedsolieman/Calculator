# Get the first number
def get_f_number():
    while True:
        try:
            f_number = float(input("Enter the first number: "))
            return f_number
        except ValueError:
            print("Please enter a numerical value.")


# Get the operator
def get_operator():
    while True:
        operator = input("Enter the kind of operation + ,  - ,  *  , / , % or **: ")

        if operator in ["+", "-", "*", "/","%","**"]:
            return operator
        else:
            print("The operator is not defined. Please enter + ,  - ,  *  , / , % or **.")


# Get the second number
def get_s_number(operator):
    while True:
        try:
            s_number = float(input("Enter the second number: "))

            if operator in ["/","%"] and s_number == 0:
                print("You cannot use zero with / or %.")
            else:
                return s_number

        except ValueError:
            print("Please enter a numerical value.")


# Calculate the result
def calculate(f_number, operator, s_number):

    if operator == "+":
        result = f_number + s_number

    elif operator == "-":
        result = f_number - s_number

    elif operator == "*":
        result = f_number * s_number

    elif operator == "/":
        result = f_number / s_number
        
    elif operator == "%":
        result = f_number % s_number
        
    elif operator == "**":
        result = f_number ** s_number

    return result

def calculation():
    while True:
    
        f_number = get_f_number()
    
        operator = get_operator()
    
        s_number = get_s_number(operator)
    
        result = calculate(f_number, operator, s_number)
    
        print("Result:", result)
        # save the operation in history
        history.append(f"{f_number} {operator} {s_number} = {result}")
        
    
        while True:
            repeat = input(
                "Do you want to perform another operation? y or n: "
            ).lower()
    
            if repeat in ["y", "n"]:
                break
            else:
                print("Please enter y or n.")
    
        if repeat == "n":
            break

# Main program
print("========== CALCULATOR =========")
history = []
while True:
    message = """1. New calculation
2. Show history
3. Exit"""
    print(message)
    while True:
        choice = input("Choose a number: ")
        if choice in ["1","2","3"]:
            break
        else:
            print("please enter 1 , 2 or 3")

    if choice == "1":
        calculation()
    elif choice == "2":
        print("____________ History ___________")
        if history:
            for number, item in enumerate(history, 1):
                print(f"{number}. {item}")
        else:
            print("the history is empty")
    
    elif choice == "3":
        break