def is_palindrome(s):
    show = str(s).lower()  
    reverse = s[::-1]
    print('Reverse is =' ,reverse)
    return show == s[::-1]


text = input("Enter a word, phrase, or number: ")

if is_palindrome(text):
    print(f"'{text}' is a palindrome.")
else:
    print(f"'{text}' is not a palindrome.")

    