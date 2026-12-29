matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

new_matrix = [number * number for row in matrix for number in row if number % 2 == 0]

print(new_matrix)

students = [
    {"name": "Ibrahim", "scores": [70, 85, 90]},
    {"name": "John", "scores": [45, 60, 55]},
    {"name": "Mary", "scores": [80, 95, 88]}
]

new_students = [score for student in students for score in student["scores"] if score >= 80]
print(new_students)

matrixes = [
    [1, 5, 3],
    [4, 5, 6],
    [7, 8, 9]
]

new_mat = [num for row in matrixes for num in row  if row[0] > 3 if num % 2 == 0]
print(new_mat)