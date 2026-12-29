numbers = [1, 2, 2, 3, 3, 4, 5, 5]

filt = {number * number for number in numbers}

print(filt)

numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]

new_num = {number * number for number in numbers if number > 3}
print(new_num)

names = ["ibrahim", "john", "mary", "david"]

new_names = {name.upper() for name in names}
print(new_names)