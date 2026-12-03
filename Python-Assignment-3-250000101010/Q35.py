# Write a program to sort a list in ascending and descending order.

lst = [45, 12, 78, 3, 56]
print("Ascending :", sorted(lst))
print("Descending:", sorted(lst, reverse=True))
lst.sort()
print("In-place sort:", lst)
