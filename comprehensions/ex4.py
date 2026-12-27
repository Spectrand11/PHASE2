names = ["Ibrahim", "John", "Mary", "David"]

ord_names = {name : len(name) for name in names}

print(ord_names)

products = ["Laptop", "Phone", "Tablet"]
prices = [500, 300, 200]

pro_price = {product:price for (product,price) in zip(products,prices)}

print(pro_price)

prices = {
    "Laptop": 500,
    "Phone": 300,
    "Tablet": 200
}

transformed = {key.upper(): value * 1.10 for key, value in prices.items()}
print(transformed)

price = {
    "Laptop": 500,
    "Phone": 300,
    "Tablet": 200,
    "Mouse": 40,
    "Keyboard": 80
}

filtered = {key:value for key, value in price.items() if value > 100}
print(filtered)

names = ["Ibrahim", "John", "Mary"]

ordered = {name:index for index, name in enumerate(names)}
print(ordered)