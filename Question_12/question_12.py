total = 0

file = open("numbers.txt", "r")
for line in file:
    try:
        total = total + int(line)
    except ValueError:
        print("Skipped invalid line:", line.strip())
file.close()

print("Sum =", total)
