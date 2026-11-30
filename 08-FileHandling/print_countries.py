
with open('countries.txt', 'r') as file:
    contries = file.read()
    for line in file:
        print(line,contries)