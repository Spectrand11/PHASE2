i_students = {
    "Ibrahim": 85,
    "John": 45,
    "Mary": 92,
    "David": 70
}

result = sorted(i_students.items())
print(result)

students = [
    {"name": "Ibrahim", "score": 85},
    {"name": "John", "score": 45},
    {"name": "Mary", "score": 92},
    {"name": "David", "score": 70}
]

result = sorted(students, key= lambda student:student["score"], reverse = True)

numbers = [4, 15, 8, 23, 12, 7, 30, 18]

new_num = sorted([number * 3 for number in numbers if number > 10], reverse= True)
print(new_num)