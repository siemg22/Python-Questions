# "a" means add to the file without deleting the old lines
file = open("log.txt", "a")
file.write("User logged in\n")
file.close()

file = open("log.txt", "r")
print(file.read())
file.close()
