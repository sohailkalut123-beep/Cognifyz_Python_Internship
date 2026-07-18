def calculator(num1, num2, operator):
    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            return "Error! Division by zero is not allowed."
        return num1 / num2

    elif operator == "%":
        if num2 == 0:
            return "Error! Modulus by zero is not allowed."
        return num1 % num2
    else:
        return "Invalid Operator!"
print("====== Simple Calculator ======")
num1 = float(input("Enter First Number: "))
operator = input("Enter Operator (+, -, *, /, %): ")
num2 = float(input("Enter Second Number: "))
result = calculator(num1, num2, operator)
print("Result:", result)