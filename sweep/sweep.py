from typing import List

from utilities import Segment, intersects

class Sweep:
    def __init__(self, segments: List[Segment]):
        self.segments = segments

    def sweep(self) -> int:
        """performs a sweep on the set of segments given at construction.
        Assumes: No high order intersections. No vertical Segments.
        Returns:
            int: number of intersection points.
        """
        pass