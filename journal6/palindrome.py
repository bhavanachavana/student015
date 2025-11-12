import sys

# Check if argument is provided
if len(sys.argv) == 2:
    script_name = sys.argv[0]
    user_input = sys.argv[1]
    print("User provided input via command line.")
else:

    user_input = input("Enter a string to check if it is a palindrome: ")

normalized_str = user_input.replace(" ", "").lower()

if normalized_str == normalized_str[::-1]:
    print(f"'{user_input}' is a palindrome.")
else:
    print(f"'{user_input}' is not a palindrome.")
