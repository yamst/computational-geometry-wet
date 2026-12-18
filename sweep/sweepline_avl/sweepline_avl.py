from typing import List, Tuple, Union

from utilities import Segment

class SweepLineAvl:
    head: "SweepLineAvlNode"

    class SweepLineAvlNode:
        def __init__(self, seg: Segment,
                     left: "SweepLineAvl.SweepLineAvlNode",
                     right: "SweepLineAvl.SweepLineAvlNode",
                     dad: "SweepLineAvl.SweepLineAvlNode",
                     height: int,
                     balance_factor: int):
            self.segment = seg
            self.left = left
            self.right = right
            self.dad = dad
            self.height = height
            self.balance_factor = balance_factor
    # Class SweepLineAvlNode

    def __init__(self, num_segments: int):
        # Assume segments have ids 0..num_segments-1.
        self.head = None
        # node_of[segment.id] is the node currently holding that segment (or None).
        self.node_of: List[Union[SweepLineAvl.SweepLineAvlNode, None]] = [None] * num_segments

    @staticmethod
    def _is_less_than(segment1: Segment, segment2: Segment, x: float):
        # Assumes x is in both of the segments.
        # On an exact tie (segment starts on the other), order as BEFORE the intersection.
        y1, y2 = segment1.calc(x), segment2.calc(x)
        if y1 != y2:
            return y1 < y2
        return segment1.a() > segment2.a()

    def _set_segment(self, node: SweepLineAvlNode, segment: Segment):
        node.segment = segment
        self.node_of[segment.id] = node

    @staticmethod
    def _recalculate_height_and_balance(node: SweepLineAvlNode):
        # Recalculates height, balance for node, assuming correctness of sons.
        if node is not None:
            height_left = node.left.height if node.left else 0
            height_right = node.right.height if node.right else 0
            node.height = 1 + max(height_left, height_right)
            node.balance_factor = height_left - height_right

    def _update_dad(self, 
                    old_son: SweepLineAvlNode,
                    new_son: Union[SweepLineAvlNode, None]):
        # Puts new_son (possibly None) in old_son's place under old_son's dad.
        dad = old_son.dad
        if new_son is not None:
            new_son.dad = dad
        if dad is None:
            assert self.head is old_son
            self.head = new_son
        elif dad.left is old_son:
            dad.left = new_son
        else:
            assert dad.right is old_son
            dad.right = new_son

    def _rr_roll(self, node: SweepLineAvlNode) -> SweepLineAvlNode:
        L = node.left
        assert L is not None
        G = L.right

        self._update_dad(node, L)

        node.dad = L
        node.left = G
        if G is not None:
            G.dad = node
        L.right = node

        SweepLineAvl._recalculate_height_and_balance(node)
        SweepLineAvl._recalculate_height_and_balance(L)
        return L

    def _ll_roll(self, node: SweepLineAvlNode) -> SweepLineAvlNode:
        L = node.right
        assert L is not None
        G = L.left

        self._update_dad(node, L)

        node.dad = L
        node.right = G
        if G is not None:
            G.dad = node
        L.left = node

        SweepLineAvl._recalculate_height_and_balance(node)
        SweepLineAvl._recalculate_height_and_balance(L)
        return L

    def _lr_roll(self, node: SweepLineAvlNode):
        assert node.left is not None and node.left.right is not None
        self._ll_roll(node.left)
        return self._rr_roll(node)

    def _rl_roll(self, node: SweepLineAvlNode):
        assert node.right is not None and node.right.left is not None
        self._rr_roll(node.right)
        return self._ll_roll(node)


    def _update_up_tree(self, node: SweepLineAvlNode):
        while node is not None:
            SweepLineAvl._recalculate_height_and_balance(node)

            if node.balance_factor >= 2 and node.left.balance_factor >= 0:
                node = self._rr_roll(node)
            elif node.balance_factor >= 2 and node.left.balance_factor < 0:
                node = self._lr_roll(node)
            elif node.balance_factor <= -2 and node.right.balance_factor > 0:
                node = self._rl_roll(node)
            elif node.balance_factor <= -2 and node.right.balance_factor <= 0:
                node = self._ll_roll(node)
            node = node.dad


    def insert(self, segment: Segment, x: float) -> None:
        """Insert segment given current sweep line position. Assumes no duplicate inserts.

        Args:
            segment (Segment): New segment encountered in sweep.
            x (float): current Sweep line position.
        """
        if self.head is None:
            self.head = self.SweepLineAvlNode(segment, None, None, None, 1, 0)
            self.node_of[segment.id] = self.head
            return

        current = self.head
        next = self.head
        goes_left = False
        while next is not None:
            current = next
            goes_left = self._is_less_than(segment, current.segment, x)
            next = current.left if goes_left else current.right

        new_node = self.SweepLineAvlNode(segment, None, None, current, 1, 0)
        self.node_of[segment.id] = new_node
        if goes_left:
            current.left = new_node
        else:
            current.right = new_node

        self._update_up_tree(current)


    def _find_node(self, segment: Segment) -> SweepLineAvlNode:
        node = self.node_of[segment.id]
        assert node is not None and node.segment.id == segment.id
        return node

    @staticmethod
    def _find_prev(node: SweepLineAvlNode) -> Union[SweepLineAvlNode, None]:
        if node.left is not None:
            node = node.left
            while node.right is not None:
                node = node.right
            return node

        while node.dad is not None and node is node.dad.left:
            node = node.dad
        return node.dad

    @staticmethod
    def _find_next(node: SweepLineAvlNode) -> Union[SweepLineAvlNode, None]:
        if node.right is not None:
            node = node.right
            while node.left is not None:
                node = node.left
            return node
        
        while node.dad is not None and node is node.dad.right:
            node = node.dad
        return node.dad

    def find_prev_segment(self, segment: Segment) -> Union[Segment, None]:
        """Find neighboring segment from below.

        Args:
            segment (Segment): Segment assumed to be in the tree.

        Returns:
            Union[Segment, None]: Segment below or None if there isn't one.
        """
        node = SweepLineAvl._find_prev(self._find_node(segment))
        return node.segment if node else None

    def find_next_segment(self, segment: Segment) -> Union[Segment, None]:
        """Find neighboring segment from above.

        Args:
            segment (Segment): Segment assumed to be in the tree.

        Returns:
            Union[Segment, None]: Segment above or None if there isn't one.
        """
        node = SweepLineAvl._find_next(self._find_node(segment))
        return node.segment if node else None

    def remove(self, segment: Segment) -> None:
        """ Remove a segment from the Tree.

        Args:
            segment (Segment): Segment to be removed. Must be in tree
        """
        node = self._find_node(segment)
        assert node is not None
        self.node_of[segment.id] = None

        if node.left is not None and node.right is not None:
            # Move successor's segment here, then proceed with childless successor.
            following = SweepLineAvl._find_next(node)
            self._set_segment(node, following.segment)
            node = following

        child = node.left if node.left is not None else node.right
        dad = node.dad
        self._update_dad(node, child)
        self._update_up_tree(dad)

    def swap_with_adjacent(self, segment: Segment, other: Segment) -> Tuple[Segment, Segment]:
        """ This method must be called when the sweepline goes through an intersection point.
        It swaps the positions of two neighboring segments who switched in order.

        Args:
            segment (Segment): First segment involved in the intersection.
            other (Segment): Second segment involved.

        Raises:
            IndexError: If the two segments aren't found as neighbors.
            This must be the case because they intersect, and there can't be more
            segments at the same y-coordinate.

        Returns:
            Tuple[Segment, Segment]: Lower new segment and upper new segment
        """
        node = self._find_node(segment)
        other_node = self._find_node(other)

        if SweepLineAvl._find_next(node) is other_node:
            # segment was below other; after the swap it is above.
            lesser, greater = other, segment
        elif SweepLineAvl._find_prev(node) is other_node:
            lesser, greater = segment, other
        else:
            raise IndexError("Intersecting segments are not adjacent in the sweep line.")

        self._set_segment(node, other)
        self._set_segment(other_node, segment)
        assert greater.a() >= lesser.a()
        return lesser, greater
