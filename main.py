from sweep_manager import SweepManager
from parser import Parser

INPUT_FILE = "example_input.txt"
OUTPUT_FILE = "output.txt"

def main():
    with open(INPUT_FILE, "r") as input:
        all_lists = Parser.parse_input(input)

    manager = SweepManager(all_lists)
    results = manager.perform_sweeps()
    Parser.write_results(OUTPUT_FILE, results)

if __name__ == "__main__":
    main()