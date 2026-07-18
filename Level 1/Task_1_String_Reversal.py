def reverse_string(text):
    return text[::-1]

while True:
    print("-" * 50)
    user_input = input("Enter text (or type 'exit' to quit): ")

    if user_input.lower() == "exit":
        print("-" * 50)
        print("Program Closed.")
        print("-" * 50)
        break

    print("-" * 50)
    print("Reversed String:", reverse_string(user_input))