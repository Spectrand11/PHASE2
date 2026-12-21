import argparse

parser = argparse.ArgumentParser()

parser.add_argument("name")

parser.add_argument("--verbose",action="store_true")

parse = parser.parse_args()
if parse.verbose:
    print(f"Hello {parse.name}\nVerbose mode enabled")