ch = input("Enter the character ")

if ch.isalpha():
    print("The entered character is an Alphabet.")
elif ch.isdigit():
    print("The entered character is a Digit.")
else:
    print("The entered character is neither an alphabet nor a digit.")
