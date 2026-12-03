# Write a program to find the second-largest element in a list.

lst = [45, 12, 78, 3, 56, 78]
unique = sorted(set(lst))
if len(unique) >= 2:
    print("Second largest =", unique[-2])
else:
    print("No second largest element")
