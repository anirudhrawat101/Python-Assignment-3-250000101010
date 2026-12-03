# Write a program to count the number of vowels in a given string.

s = input("Enter a string: ")
count = 0
for ch in s.lower():
    if ch in "aeiou":
        count += 1
print("Number of vowels =", count)
