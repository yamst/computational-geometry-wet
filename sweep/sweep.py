from heapq import heappush, heappop
from typing import List

from sweep.sweepline_avl import SweepLineAvl
from sweep.heap_point import PointType, HeapPoint
from utilities import Segment, intersection

class Sweep:
    def __init__(self, segments: List[Segment]):
        self.segments = segments
        self.event_queue : List[HeapPoint] = []
        self.status = SweepLineAvl(len(segments))

        for i, segment in enumerate(self.segments):
            segment.id = i

        for segment in self.segments:
            p_new = HeapPoint(segment.p.x, segment.p.y, PointType.START, segment)
            q_new = HeapPoint(segment.q.x, segment.q.y, PointType.END, segment)
            heappush(self.event_queue, p_new)
            heappush(self.event_queue, q_new)

    def _check_for_intersection(self, segment: Segment, neighbor: Segment, current_x: float):
        # Deterministic order for duplicate intersection event detections.
        if segment.id > neighbor.id:
            segment, neighbor = neighbor, segment

        p = intersection(segment, neighbor)
        # Intersections left of sweep line ignored.
        # Intersections at sweep lines are added (intersection at start).
        if p is None or p.x < current_x:
            return

        new_intersection = HeapPoint(p.x, p.y, PointType.INTERSECTION, segment, neighbor)
        heappush(self.event_queue, new_intersection)

    def _handle_start(self, heap_point: HeapPoint):
        segment = heap_point.related_segment
        self.status.insert(segment, heap_point.x)

        upper_neighbor = self.status.find_next_segment(segment)
        lower_neighbor = self.status.find_prev_segment(segment)

        for neighbor in [lower_neighbor, upper_neighbor]:
            if neighbor is not None:
                self._check_for_intersection(segment, neighbor, heap_point.x)

    def _handle_end(self, heap_point: HeapPoint):
        segment = heap_point.related_segment
        upper_neighbor = self.status.find_next_segment(segment)
        lower_neighbor = self.status.find_prev_segment(segment)

        self.status.remove(segment)
        if lower_neighbor is not None and upper_neighbor is not None:
            self._check_for_intersection(lower_neighbor, upper_neighbor, heap_point.x)
        
    def _handle_intersection(self, heap_point: HeapPoint):
        lower, upper = self.status.swap_with_adjacent(heap_point.related_segment,
                                                      heap_point.other_segment)

        upper_neighbor = self.status.find_next_segment(upper)
        lower_neighbor = self.status.find_prev_segment(lower)

        if upper_neighbor is not None:
            self._check_for_intersection(upper, upper_neighbor, heap_point.x)
        if lower_neighbor is not None:
            self._check_for_intersection(lower, lower_neighbor, heap_point.x)

    def sweep(self) -> int:
            """performs a sweep on the set of segments given at construction.
            Assumes: No high order intersections. No vertical Segments.
            Returns:
                int: number of intersection points.
            """
            counter = 0
            previous = None

            while self.event_queue:
                current = heappop(self.event_queue)

                # Ignore duplicates. Identical events pop consecutively.
                if current != previous:
                    previous = current
                    POINTTYPETOHANDLER[current.point_type](self, current)
                    counter += 1 if PointType.INTERSECTION == current.point_type else 0

            return counter

POINTTYPETOHANDLER = {PointType.START: Sweep._handle_start,
                      PointType.END: Sweep._handle_end,
                      PointType.INTERSECTION: Sweep._handle_intersection}