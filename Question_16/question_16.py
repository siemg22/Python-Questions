grades = {"John": "A", "Sara": "B", "Musa": "A"}
new_dict = {}

for name in grades:
    grade = grades[name]
    if grade not in new_dict:
        new_dict[grade] = []
    new_dict[grade].append(name)

print(new_dict)
