# Write a program to check whether a given string starts and ends with a particular character.

s = input("Enter a string: ")
ch = input("Enter a character: ")
print("Starts with", ch, ":", s.startswith(ch))
print("Ends with", ch, ":", s.endswith(ch))
