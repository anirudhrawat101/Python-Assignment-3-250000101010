# Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.

t = (1, 2, 3)
try:
    t[0] = 100
except TypeError as e:
    print("Error:", e)

modified = (100,) + t[1:]    # build a new tuple
print("Original:", t)
print("Modified:", modified)
