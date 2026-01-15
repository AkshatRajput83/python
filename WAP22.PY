chars = input("Enter characters: ")
for ch in chars:
    if ch.isalpha():
        print(ch, "=> Alphabet")
    elif ch.isdigit():
        print(ch, "=> Digit")
    else:
        print(ch, "=> Special Character")

