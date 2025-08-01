def calculate(num1,operator,num2):
    if operator == '+':
        return num1+num2
    elif operator =='-':
        return num1-num2
    elif operator == '*':
        return num1*num2
    elif operator == '/':
        if num2 == 0:
            raise ValueError("Division by zero is not allowed")
        return num1/num2
    else:
        raise ValueError("Invalid operator. Please select a operator from these (+,-,* or /)")
def main():
    print("Simple calculator (type 'exit' to quit)")
    print("Enter the expression as : number operator number (eg: 6 * 7)")
    
    while True:
    
        try:
            user_input = input("> ").strip()
            if user_input.lower() == 'exit':
                print("Goodbye!")
                break
        
            parts = user_input.split()
            if len(parts) != 3:
                print("Invalid input. Use format: number operator number")
                continue
            num1 =float(parts[0])
            operator =parts[1]
            num2 =float(parts[2])
    
            result= calculate(num1, operator, num2)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error : {e}")
        except Exception as e:
            print(f"An unexpected error occured: {e}")
if __name__ == "__main__":
    main()
