import argparse

parser = argparse.ArgumentParser()

parser.add_argument("name", help="Name of a person")
parser.add_argument("--age",type=int,default=18,help="Age of a person")
parser.add_argument("--verbose",action="store_true",help="True or false")
parse = parser.parse_args()


if parse.verbose:
    print(f"Name: {parse.name}\nAge: {parse.age}\nVerbose mode enabled.")
else:
    print(f"Name: {parse.name}\nAge: {parse.age}")