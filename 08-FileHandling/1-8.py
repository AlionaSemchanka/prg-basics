# Open the file and read its contents
file_name = 'pets.txt'

word_count = 0

with open(file_name, 'r') as file:
    for line in file:
        words = line.split()
        word_count += len(words)

print("\n\nNumber of words:", word_count)
