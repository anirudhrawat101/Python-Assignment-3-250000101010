# Write a program to count uppercase and lowercase characters in a string.

s = input("Enter a string: ")
upper = lower = 0
for ch in s:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
print("Uppercase characters =", upper)
print("Lowercase characters =", lower)
