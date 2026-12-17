from utilities import Point, Segment
from enum import Enum

class PointType(Enum):
    START = 1
    END = 2
    INTERSECTION = 3

class HeapPoint(Point):
    point_type: PointType
    related_segment: Segment

    def __init__(self, x: float, y: float, point_type: PointType, segment: Segment):
        super().__init__(x, y)
        self.point_type = point_type
        # For intersection points, related segment can be either.
        self.related_segment = segment

    def __lt__(self, other: "HeapPoint"):
        return self.x < other.x
