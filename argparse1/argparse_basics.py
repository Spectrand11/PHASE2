import argparse

parser = argparse.ArgumentParser()

parser.add_argument("name",help="Name of a person")

parser.add_argument("--age", type=int, help="Age of a person")

parse = parser.parse_args()

print(parse.name)
print(parse.age)

