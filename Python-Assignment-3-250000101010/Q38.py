# Write a program to remove duplicate elements from a list.

lst = [1, 2, 2, 3, 4, 4, 5, 1]
result = []
for x in lst:
    if x not in result:
        result.append(x)
print("Original :", lst)
print("Unique   :", result)
