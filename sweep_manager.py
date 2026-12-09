from typing import List

from utilities import Point, Segment
from sweep_naive import Sweep

class SweepManager:
    def __init__(self, all_sets: List[List[Segment]]):
        self.all_sets = all_sets

    def perform_sweeps(self) -> List[int]:
        results = []
        for segment_set in self.all_sets:
            single_sweep = Sweep(segment_set)
            results.append(single_sweep.sweep())
        return results



