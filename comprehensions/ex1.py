numbers = [2, 5, 8, 11, 14, 17, 20]

new_list = [number ** 2 for number in numbers]

print(new_list)

new_even = [number for number in numbers if number % 2 == 0]
print(new_even)

trans_fil = [number*2 for number in numbers if number % 2 == 0]
print(trans_fil)

our_numbers = [3, 6, 9, 12, 15]
transform = [number * 2  if number % 2 == 0 else number**2 for number in our_numbers]
print(transform)