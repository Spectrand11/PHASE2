words = ("python", "java", "javascript", "go", "rust")

fours = [word.upper() for word in words if len(word) > 4]
print(fours)

prices = {
    "laptop": 500000,
    "phone": 250000,
    "mouse": 15000,
    "keyboard": 35000
}

products = [name for name, price in prices.items() if price > 100000]
print(products)

names = ["Ibrahim", "John", "Mary", "David"]
scores = [85, 45, 92, 70]

our_dict = {name:score for name,score in zip(names,scores) if score >= 70}
print(our_dict)

subjects = ["Python", "Mathematics", "Physics", "English"]
new_sub = {value:key for key, value in enumerate(subjects, start=1)}
print(new_sub)

scores = [45, 89, 12, 76, 93, 54]
new_scores = sorted(scores, reverse=True)
print(scores)
print(new_scores)

products = ["Laptop", "Mouse", "Keyboard", "Phone", "Monitor"]
new_prod = sorted(products, reverse=True,key=len)
print(new_prod)