numbers = [[2, 4], [6, 8], [10, 12]]

new_num = [number*2 for row in numbers for number in row]
print(new_num)

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

new_mat = [[number*3 for number in row] for row in matrix]
print(new_mat)

letters = ["A", "B", "C"]
numbers = [1, 2]

comb = [(letter,number) for letter in letters for number in numbers]
print(comb)
