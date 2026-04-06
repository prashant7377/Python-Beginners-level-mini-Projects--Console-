HISTORY_FILE = "history.txt"

#Shoe history
def show_history():
    file = open(HISTORY_FILE, 'r')
    
    #Read lines in thst file
    lines = file.readlines()

    if len(lines) == 0:
        print("No history Found!")
    else:
        for line in reversed(lines):
            print(line.strip())
    file.close()

#Clear history
def clear_history():
    file = open(HISTORY_FILE, 'w')
    file.close()
    print("History cleared.")

#Save To history
def save_to_history(equation, result):
    file = open(HISTORY_FILE, 'a')
    file.write(equation + "=" + str(result) + "\n")
    file.close()

#Calculation 
def calculation(user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print("Invalid input. Use Format: number operator number eg.(5+5)")
        return
     
    num1 = float(parts[0])
    op = parts[1]
    num2 = float(parts[2])

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            print("Cant divide by Zero!")
        result = num1 / num2
    elif op == "%":
        result = num1 % num2
    elif op == "**":
        result = num1 ** num2
    else:
        print("Invalis operator. Use only + - * / ** %")

    if int(result) == result:
        result = int(result)

    print("Result: ", result)  

    save_to_history(user_input, result)
  
def main():
    print("-----SIMPLE CALCULATOR {type history, clear or exit}")
    while True:
        user_input = input("Enter calculation (+ - * / ** %) or command (history, clear or exit)")

        if user_input == "exit":
            print("Goodbye.")
            break
        elif user_input == "history":
            show_history()
        elif user_input == "clear":
            clear_history()
        else:
            calculation(user_input)

main()