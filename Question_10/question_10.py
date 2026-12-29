def is_palindrome(x):
    text = str(x)
    reverse = ""
    for letter in text:
        reverse = letter + reverse
    if text == reverse:
        return True
    else:
        return False


print(is_palindrome(121))
print(is_palindrome(-121))
