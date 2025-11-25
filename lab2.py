import sys
from calculator import parse, calculate

def main():
    if len(sys.argv) != 3:
        print("Usage: python lab2.py <input_file> <output_file>")
        sys.exit(1)
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    
    with open(input_path, 'r', encoding = "utf-8") as infile:
        input_str = infile.read()

    keys = parse(input_str)
    result = calculate(keys)
    with open(output_path, 'w', encoding = "utf-8") as outfile:
        outfile.write(str(result) + '\n')

if __name__ == "__main__":
    main()

