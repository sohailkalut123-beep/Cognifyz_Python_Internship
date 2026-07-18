def is_palindrome(text):
    text = text.lower().replace(" ", "")

    if text == text[::-1]:
        return True
    return False


user_input = input("Enter a word or sentence: ")

if is_palindrome(user_input):
    print("✅ It is a Palindrome.")
else:
    print("❌ It is Not a Palindrome.")