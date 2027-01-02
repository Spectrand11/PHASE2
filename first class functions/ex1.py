def add(a,b):
    return a + b

def subtract(a,b):
    return a -b


functions = [add,subtract]

print(functions[0](4,5))
print(callable(functions[0]))

selected = functions[1]
print(selected(10,5))