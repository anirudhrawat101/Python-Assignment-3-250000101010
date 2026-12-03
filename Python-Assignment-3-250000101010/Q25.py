# Write a program to check whether two strings are equal, ignoring their case.

s1 = input("Enter first string : ")
s2 = input("Enter second string: ")
if s1.lower() == s2.lower():
    print("Strings are equal (ignoring case)")
else:
    print("Strings are not equal")
