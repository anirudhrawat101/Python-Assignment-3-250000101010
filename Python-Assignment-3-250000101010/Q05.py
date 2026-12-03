# Write a program to check whether a given string is a palindrome.

s = input("Enter a string: ")
clean = s.replace(" ", "").lower()
if clean == clean[::-1]:
    print(f'"{s}" is a palindrome')
else:
    print(f'"{s}" is not a palindrome')
