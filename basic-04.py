str1 = "Hello, World!"
print(str1)
print(str1[0]) # H
print(str1[2:5]) # llo 
print(str1[2:]) # llo, World!
print(str1 * 2) # Hello, World!Hello, World!
print(f"Length of str1: {len(str1)}") # Length of str1: 13

#走訪 by for in, java:for each, kotlin:for in
for letter in str1:
    print(f"current letter: {letter}")

