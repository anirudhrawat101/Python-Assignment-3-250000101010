# Write a program to count the number of even and odd elements in a list.

lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
even = len([x for x in lst if x % 2 == 0])
odd = len(lst) - even
print("Even elements:", even)
print("Odd elements :", odd)
