def capital(name):
    return name.upper()

names = ["ibrahim", "john", "mary", "david"]

capitalized = [capital(name) for name in names]

print(capitalized)

numbers = [1, 2, 3, 4, 5, 6, 7]

new_list = [number for number in numbers if number > 3]

print(new_list)

new_num = [2,4,6,8]

doubled = [number*2 for number in new_num ]
print(doubled)

new_numbers = [3, 7, 10, 12, 15, 18]

results = [number ** 2 for number in new_numbers if number % 2 == 0]
print(results)

letters = ["A", "B"]
numbers = [1, 2]

pairs = [(letter,number) for letter in letters for number in numbers]

print(pairs)

