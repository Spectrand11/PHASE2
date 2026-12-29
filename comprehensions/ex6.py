matrix = [[10, 20], [30, 40], [50, 60]]

numbers = [number for row in matrix for number in row if number > 25]

print(numbers)
