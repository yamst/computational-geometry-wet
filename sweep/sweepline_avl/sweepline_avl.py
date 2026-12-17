from typing import Tuple

from utilities import Segment

ERROR_MARGIN = 0.00001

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

    def __init__(self):
        self.head = None

    @staticmethod
    def _is_less_than(segment1: Segment, segment2: Segment, x: float):
        # Assumes x is in both of the segments
        # If the segments intersect, return if less than BEFORE intersection.
        if abs(segment1.calc(x) - segment2.calc(x)) < ERROR_MARGIN:
            return segment1.a() > segment2.a()
        else:
            return segment1.calc(x) < segment2.calc(x)

    @staticmethod
    def _recalculate_height_and_balance(node: SweepLineAvlNode):
        if node is None:
            return

        height_left = node.left.height if node.left else 0
        height_right = node.right.height if node.right else 0
        node.height = 1 + max(height_left, height_right)
        node.balance_factor = height_left - height_right

    @staticmethod
    def _update_dad(old_son: SweepLineAvlNode, new_son: SweepLineAvlNode):
        dad = old_son.dad
        new_son.dad = dad
        if dad is None:
            return
        if dad.left == old_son:
            dad.left = new_son
        else:
            assert dad.right == old_son
            dad.right = new_son

    @staticmethod
    def _rr_roll(node: SweepLineAvlNode):
        L = node.left
        assert L is not None and L.left is not None and node is not None
        G = L.right

        SweepLineAvl._update_dad(node, L)

        node.dad = L
        node.left = G
        G.dad = node
        L.right = node

        SweepLineAvl._recalculate_height_and_balance(node)
        SweepLineAvl._recalculate_height_and_balance(L)
        return L

    @staticmethod
    def _ll_roll(node: SweepLineAvlNode):
        L = node.right
        assert L is not None and L.right is not None and node is not None
        G = L.left

        SweepLineAvl._update_dad(node, L)

        node.dad = L
        node.right = G
        G.dad = node
        L.left = node

        SweepLineAvl._recalculate_height_and_balance(node)
        SweepLineAvl._recalculate_height_and_balance(L)
        return L

    @staticmethod
    def _lr_roll(node: SweepLineAvlNode):
        L = node.left
        G = L.right
        B3 = G.left
        B4 = G.right
        assert L is not None and G is not None and node is not None

        SweepLineAvl._update_dad(node, G)

        G.left = L
        L.dad = G
        G.right = node
        node.dad = G

        L.right = B3
        if B3 is not None:
            B3.dad = L

        node.left = B4
        if B4 is not None:
            B4.dad = node

        SweepLineAvl._recalculate_height_and_balance(node)
        SweepLineAvl._recalculate_height_and_balance(L)
        SweepLineAvl._recalculate_height_and_balance(G)
        return G

    @staticmethod
    def _rl_roll(node: SweepLineAvlNode):
        L = node.right
        G = L.left
        B3 = G.right
        B4 = G.left
        assert L is not None and G is not None and node is not None

        SweepLineAvl._update_dad(node, G)

        G.right = L
        L.dad = G
        G.left = node
        node.dad = G

        L.left = B3
        if B3 is not None:
            B3.dad = L

        node.right = B4
        if B4 is not None:
            B4.dad = node

        SweepLineAvl._recalculate_height_and_balance(node)
        SweepLineAvl._recalculate_height_and_balance(L)
        SweepLineAvl._recalculate_height_and_balance(G)
        return G


    @staticmethod
    def update_up_tree(node: SweepLineAvlNode):
        while node is not None:
            SweepLineAvl._recalculate_height_and_balance(node)

            if node.balance_factor >= 2 and node.left.balance_factor >= 0:
                node = SweepLineAvl._rr_roll(node)
            elif node.balance_factor >= 2 and node.left.balance_factor < 0:
                node = SweepLineAvl._lr_roll(node)
            elif node.balance_factor <= -2 and node.right.balance_factor >= 0:
                node = SweepLineAvl._rl_roll(node)
            elif node.balance_factor <= -2 and node.right.balance_factor < 0:
                node = SweepLineAvl._ll_roll(node)
            node = node.dad


    def insert(self, segment: Segment, x: float):
        # Assumes no duplicate segments.
        if self.head is None:
            self.head = self.SweepLineAvlNode(segment, None, None, None, 1, 0)
        else:
            current = self.head
            next = self.head
            while next is not None:
                current = next
                if self._is_less_than(segment, current.segment, x):
                    next = current.left
                else:
                    next = current.right
            assert next is None
            new_node = self.SweepLineAvlNode(segment, None, None, current, 1, 0)

            if self._is_less_than(segment, current.segment, x):
                current.left = new_node
            else:
                current.right = new_node

            SweepLineAvl.update_up_tree(current)


    def _find_segment(self, segment: Segment, x :float) -> SweepLineAvlNode:
        current = self.head

        while current is not None:
            if current.segment == segment:
                break
            if SweepLineAvl._is_less_than(segment, current.segment, x):
                current = current.left
            else:
                current = current.right
        return current

    def _find_prev(self, segment: Segment, x :float) -> SweepLineAvlNode | None:
        node = self._find_segment(segment, x)
        assert node is not None

        if node.left is not None:
            node = node.left
            while node.right is not None:
                node = node.right
            return node
        else:
            dad = node.dad
            if dad is None:
                return None

            while node == dad.left:
                temp = dad
                dad = temp.dad
                node = temp
                if dad is None:
                    return None

            if dad.left is None:
                return None
            node = dad.left
            while node.right is not None:
                node = node.right
            return node

    def find_prev_segment(self, segment: Segment, x :float):
        node = self._find_prev(segment, x)
        return node.segment if node else None

    def find_next_segment(self, segment: Segment, x :float):
            node = self._find_next(segment, x)
            return node.segment if node else None

    def _find_next(self, segment: Segment, x :float) -> SweepLineAvlNode | None:
        node = self._find_segment(segment, x)
        assert node is not None

        if node.right is not None:
            node = node.right
            while node.left is not None:
                node = node.left
            return node
        else:
            dad = node.dad
            if dad is None:
                return None

            while node == dad.right:
                temp = dad
                dad = temp.dad
                node = temp
                if dad is None:
                    return None

            if dad.right is None:
                return None
            node = dad.right
            while node.left is not None:
                node = node.left
            return node

    def remove(self, segment: Segment, x: float):
        node = self._find_segment(segment, x)
        if not node:
            raise IndexError

        if node.left is None and node.right is None:
            dad = node.dad
            SweepLineAvl._update_dad(node, None)
            SweepLineAvl.update_up_tree(dad)
        elif node.left is None:
            dad = node.dad
            SweepLineAvl._update_dad(node, node.right)
            SweepLineAvl.update_up_tree(dad)
        elif node.right is None:
            dad = node.dad
            SweepLineAvl._update_dad(node, node.left)
            SweepLineAvl.update_up_tree(dad)
        else:
            following = self._find_next(node.segment, x)
            node.segment = following.segment
            dad = following.dad
            SweepLineAvl._update_dad(following, None)
            SweepLineAvl.update_up_tree(dad)

    # Also returns lower new segment, upper new segment
    # Assumes only two segments can intersec at a single point.
    def swap_with_adjacent(self, segment: Segment, x: float) -> Tuple[Segment, Segment]:
        node = self._find_segment(segment, x)
        cand1 = self._find_prev(segment, x)
        cand2 = self._find_next(segment, x)

        # other_segment will save the greater segment.
        if abs(cand1.segment.calc(x) - node.segment.calc(x)) < ERROR_MARGIN:
            other_segment = cand1.segment
            cand1.segment = node.segment
            node.segment = other_segment
            lesser, greater = cand1.segment, node.segment
        elif abs(cand2.segment.calc(x) - node.segment.calc(x)) < ERROR_MARGIN:
            other_segment = cand2.segment
            cand2.segment = node.segment
            node.segment = other_segment
            lesser, greater = node.segment, cand2.segment
        else:
            raise IndexError("No adjacent segment in intersection swap.")
        assert greater.a() >= lesser.a()
        return lesser, greater