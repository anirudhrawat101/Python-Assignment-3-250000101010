# Write a program to find the index of a specified element in a list.

lst = [10, 20, 30, 40, 50]
x = 40
if x in lst:
    print(f"Index of {x} =", lst.index(x))
else:
    print(x, "not found")
