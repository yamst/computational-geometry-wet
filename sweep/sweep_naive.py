from typing import List

from utilities import Segment, intersects

class Sweep:
    def __init__(self, segments: List[Segment]):
        self.segments = segments

    def sweep(self) -> int:
        """performs a naive sweep on the set of segments given at construction.
        Assumes: No high order intersections. No vertical Segments.
        Returns:
            int: number of intersection points.
        """
        intersections = 0
        n = len(self.segments)
        for i in range(n):
            for j in range(i+1, n):
                if intersects(self.segments[i], self.segments[j]):
                    intersections +=1
        return intersections