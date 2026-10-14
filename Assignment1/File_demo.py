# Write a program to read a file and count how many vowels are present in its content.
file = open("demo.txt", "r")
content = file.read()
count = 0
for ch in content:
    if ch.lower() in "aeiou":
        count += 1
print("Number of vowels:", count)
file.close()

# Read all lines from a file into a list. Print the total number of lines and display the 2nd and 4th line.
file = open("demo.txt", "r")
lines = file.readlines()
print("Total lines:", len(lines))
print("2nd Line:", lines[1])
print("4th line:", lines[3])
file.close()

# Take a sentence from the user, split it into words, and store them in a list. Print the longest word.
sentence = input("Enter a sentence: ")
words = sentence.split()
longest = words[0]
for word in words:
    if len(word) > len(longest):
        longest = word
print("Longest word:", longest)

# Read a file, split its content into words, and store them in a list.
# Print the total number of words.
# Print all unique words.
file = open("demo.txt", "r")
content = file.read()
words = content.split()
print("Total number of words: ", len(words))
unique_words = set(words)
print("Unique words: ")
for word in unique_words:
    print(word)
file.close()