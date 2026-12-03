# Write a program to find the longest word in a given sentence using string operations.

sentence = input("Enter a sentence: ")
longest = max(sentence.split(), key=len)
print("Longest word =", longest, "(length", len(longest), ")")
