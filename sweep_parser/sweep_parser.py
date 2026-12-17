from typing import List
from io import TextIOWrapper
from utilities import Point, Segment

class SweepParser:
    def __init__(self):
        pass

    @staticmethod
    def parse_input(file: TextIOWrapper) -> List[List[Segment]]:
        """ Parses input file in format specified in the instructions. first integer specifying number of sets.
        Then for each set an integer specifying number of segments, and then the segments given by x1 y1 x2 y2. 
        Ends with -1 

        Args:
            file (TextIOWrapper): Opened readable input text file

        Returns:
            List[List[Segment]]: For each set, List of segment objects in the set.
        """
        # Spacing is insignificant, format is as described and ends with -1
        values = file.read().split()
        all_sets = []
        n = int(values[0])
        index = 1

        for _ in range(n):
            segments = SweepParser._parse_single_set(values, index)
            all_sets.append(segments)
            index += (1 + 4 * len(segments))

        assert (-1 == int(values[index])) and index == len(values) - 1
        return all_sets

    @staticmethod
    def write_results(filename: str, results: List[int]) -> None:
        """ Write the results to a file, line by line.

        Args:
            filename (str): Unopened output file name. Will be overwritten
            results (List[int]): number of intersections in each set.
        """
        with open(filename, "w") as file:
            for result in results:
                file.write(f"{result}\n")

    @staticmethod
    def _parse_single_set(values: List[str], index) -> List[Segment]:
        # Parses a single seg-set starting at an index in the whitespace seperated list of inputs.
        m = int(values[index])
        index += 1
        segments = []

        for j in range(m):
            coordinates_floats = [float(values[index + k]) for k in range(4)]
            index += 4

            p = Point(*coordinates_floats[0:2])
            q = Point(*coordinates_floats[2:4])
            segments.append(Segment(p,q))

        return segments
