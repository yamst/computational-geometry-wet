from enum import Enum
from typing import Union

from utilities import Point, Segment

class PointType(Enum):
    START = 1
    INTERSECTION = 2
    END = 3

class HeapPoint(Point):
    point_type: PointType
    related_segment: Segment
    other_segment: Union[Segment, None]

    def __init__(self, x: float, y: float, point_type: PointType, segment: Segment,
                 other_segment: Union[Segment, None] = None):
        super().__init__(x, y)
        self.point_type = point_type

        self.related_segment = segment
        self.other_segment = other_segment

    def _compare_fields(self):
        other_id = self.other_segment.id if self.other_segment is not None else -1
        return (self.x, self.point_type.value, self.related_segment.id, other_id)

    def __lt__(self, other: "HeapPoint"):
        if type(other) is not HeapPoint:
            raise ValueError
        return self._compare_fields() < other._compare_fields()

    def __eq__(self, other: "HeapPoint") -> bool:
        if type(other) is not HeapPoint:
            return False
        return self._compare_fields() == other._compare_fields()
