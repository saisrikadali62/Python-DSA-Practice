# DSA Problem 2: Reverse a String

word = "python"

# Method 1: Using slicing
print(word[::-1])

# Method 2: Using for loop
for i in range(5, -1, -1):
    print(word[i], end="")
