from heapq import heapify, heappush, heappop
from typing import List

from sweep.sweepline_avl import SweepLineAvl
from sweep.heap_point import PointType, HeapPoint
from utilities import Segment, intersection



class Sweep:

    def __init__(self, segments: List[Segment]):
        self.segments = segments
        self.event_queue : List[HeapPoint] = []
        self.status = SweepLineAvl()

        for segment in self.segments:
            p_new = HeapPoint(segment.p.x, segment.p.y, PointType.START, segment)
            q_new = HeapPoint(segment.q.x, segment.q.y, PointType.END, segment)
            heappush(self.event_queue, p_new)
            heappush(self.event_queue, q_new)

    def _check_for_intersection(self, segment: Segment, neighbor: Segment):
        p = intersection(segment, neighbor)
        assert p is not None

        new_intersection = HeapPoint(p.x, p.y, PointType.INTERSECTION, segment)
        heappush(self.event_queue, new_intersection)

    def _handle_start(self, heap_point: HeapPoint):
        segment = heap_point.related_segment
        self.status.insert(segment, heap_point.x)

        upper_neighbor = self.status.find_next_segment(segment, heap_point.x)
        lower_neighbor = self.status.find_prev_segment(segment, heap_point.x)

        if upper_neighbor:
            self._check_for_intersection(segment, upper_neighbor)
        if lower_neighbor:
            self._check_for_intersection(segment, lower_neighbor)

    def _handle_end(self, heap_point: HeapPoint):
        segment = heap_point.related_segment
        upper_neighbor = self.status.find_next_segment(segment, heap_point.x)
        lower_neighbor = self.status.find_prev_segment(segment, heap_point.x)

        self.status.remove(segment, heap_point.x)
        if lower_neighbor is not None and upper_neighbor is not None:
            self._check_for_intersection(lower_neighbor, upper_neighbor)
        
    def _handle_intersection(self, heap_point: HeapPoint):
        segment = heap_point.related_segment

        lower, upper = self.status.swap_with_adjacent(segment, heap_point.x)

        upper_neighbor = self.status.find_next_segment(upper, heap_point.x)
        lower_neighbor = self.status.find_prev_segment(lower, heap_point.x)

        if upper_neighbor is not None:
            self._check_for_intersection(upper, upper_neighbor)
        if lower_neighbor is not None:
            self._check_for_intersection(lower, lower_neighbor)

    def sweep(self) -> int:
            """performs a sweep on the set of segments given at construction.
            Assumes: No high order intersections. No vertical Segments.
            Returns:
                int: number of intersection points.
            """
            counter = 0

            while self.event_queue:
                current = heappop(self.event_queue)
                POINTTYPETOHANDLER[current.point_type](self, current)

                if PointType.INTERSECTION == current.point_type:
                    counter += 1
            return counter


POINTTYPETOHANDLER = {PointType.START: Sweep._handle_start,
                      PointType.END: Sweep._handle_end,
                      PointType.INTERSECTION: Sweep._handle_intersection}