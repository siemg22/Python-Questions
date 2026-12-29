try:
    file = open("message.txt", "r")
    text = file.read()
    file.close()
    print(text.upper())
except FileNotFoundError:
    print("File not found")
