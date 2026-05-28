import sys

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")

if len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

filename = sys.argv[1]

if not filename.endswith(".py"):
    sys.exit("Not a python file")

try:
    with open(filename, 'r') as fp:
        lines = sum(1 for line in fp
                    if line.strip() != "" and not line.strip().startswith("#"))
        print(lines)
except FileNotFoundError:
    sys.exit("File does not exist")