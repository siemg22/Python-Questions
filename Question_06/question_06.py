numbers = []

file = open("sales.txt", "r")
for line in file:
    try:
        number = int(line)
        numbers.append(number)
    except ValueError:
        print("Skipped invalid line:", line.strip())
file.close()

total = 0
for number in numbers:
    total = total + number

print("Total sales:", total)
