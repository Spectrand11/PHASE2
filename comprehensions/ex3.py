flat = []
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flat = [number for lis in matrix for number in lis if number % 2 == 0]
print(flat)

letters = ["A", "B", "C"]
numbers = [1, 2, 3]

pairs = [(letter,number) for letter in letters for number in numbers if letter != "B"]

print(pairs)