from sweep_manager import SweepManager
from sweep_parser import SweepParser

INPUT_FILE = "example_input.txt"
OUTPUT_FILE = "example_output.txt"

def main():
    with open(INPUT_FILE, "r") as input:
        all_lists = SweepParser.parse_input(input)

    manager = SweepManager(all_lists)
    results = manager.perform_sweeps()
    SweepParser.write_results(OUTPUT_FILE, results)

if __name__ == "__main__":
    main()