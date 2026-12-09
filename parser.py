from typing import List
from io import TextIOWrapper
from utilities import Point, Segment

class Parser:
    def __init__(self):
        pass

    @staticmethod
    def parse_input(file: TextIOWrapper) -> List[List[Segment]]:
        all_sets = []
        n = int(file.readline())

        for _ in range(n):
            segments = Parser._parse_single_set(file)
            all_sets.append(segments)

        assert (-1 == int(file.readline()))
        return all_sets

    @staticmethod
    def write_results(filename: str, results: List):
        with open(filename, "w") as file:
            for result in results:
                file.write(f"{result}\n")

    @staticmethod
    def _parse_single_set(file: TextIOWrapper) -> List[Segment]:
        m = int(file.readline())
        segments = []

        for j in range(m):
            coordinates = file.readline().split()
            coordinates_floats = [float(x) for x in coordinates]

            assert 4 == len(coordinates_floats)
            p = Point(*coordinates_floats[0:2])
            q = Point(*coordinates_floats[2:4])
            segments.append(Segment(p,q))

        return segments
