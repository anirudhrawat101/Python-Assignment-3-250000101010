# Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.

original = [1, 2, 3]
alias = original          # direct assignment (same object)
duplicate = original.copy()   # independent shallow copy

original.append(99)
print("original :", original)
print("alias    :", alias, "(changes with original)")
print("copy()   :", duplicate, "(unaffected)")
