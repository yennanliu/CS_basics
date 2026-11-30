"""

1329. Sort the Matrix Diagonally
Medium

A matrix diagonal is a diagonal line of cells starting from some cell in
either the topmost row or leftmost column and going in the bottom-right
direction until reaching the matrix's end. For example, the matrix diagonal
starting from mat[2][0], where mat is a 6 x 3 matrix, includes cells
mat[2][0], mat[3][1], and mat[4][2].

Given an m x n matrix mat of integers, sort each matrix diagonal in
ascending order and return the resulting matrix.

Example 1:

Input: mat = [[3,3,1,1],[2,2,1,2],[1,1,1,2]]

Output: [[1,1,1,1],[1,2,2,2],[1,2,3,3]]

Example 2:

Input: mat = [[11,25,66,1,69,7],[23,55,17,45,15,52],[75,31,36,44,58,8],[22,27,33,25,68,4],[84,28,14,11,5,50]]

Output: [[5,17,4,1,52,7],[11,11,25,45,8,69],[14,23,25,44,58,15],[22,27,31,36,50,66],[84,28,75,33,55,68]]

Constraints:

m == mat.length
n == mat[i].length
1 <= m, n <= 100
1 <= mat[i][j] <= 100

"""

# V0
# IDEA : HASHMAP OF MIN-HEAPS, ONE HEAP PER DIAGONAL KEY (r - c)
#
#   every cell on one top-left -> bottom-right diagonal has the SAME r - c
#   (moving down-right adds 1 to both r and c, so the difference is fixed).
#   so r - c is a key that names the diagonal:
#
#   1. push every value into the min-heap of its key r - c
#   2. walk the matrix again in the SAME row-major order and pop that key's
#      heap into each cell
#
#   why it is sorted: row-major order reaches a diagonal's cells top-left
#   first, and a min-heap pops smallest first, so the diagonal fills ascending.
#
#   e.g. mat = [[3,3],[2,1]] -> key 0 heap: {3,1}
#        -> (0,0) pops 1, (1,1) pops 3
#
# time = O(m * n * log(min(m, n))), space = O(m * n)
import heapq
from collections import defaultdict


class Solution(object):
    def diagonalSort(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: List[List[int]]
        """
        if not mat or not mat[0]:
            return mat

        rows = len(mat)
        cols = len(mat[0])

        """
        NOTE !!!


        the structure of `diagonal_heaps`

        -> 

                ```
                heaps = {
                    r1 - c1: PQ1,
                    r2 - c2: PQ2,
                    r3 - c3: PQ3,
                    ...
                }
                ```


        -> so, it's a hashmap
        
        -> PQ is the value, and key is formed by `r-c`
        
            -> and we update the hashmap[r-c] via heapq.heappush

        """

        # step 1: diagonal key (r - c) -> min-heap of every value on it
        #         (each heap holds at most min(m, n) values, hence the log)
        diagonal_heaps = defaultdict(list)
        for r in range(rows):
            for c in range(cols):
                heapq.heappush(diagonal_heaps[r - c], mat[r][c])

        # step 2: refill in the same row-major order
        for r in range(rows):
            for c in range(cols):
                # NOTE !!! row-major order visits a diagonal top-left first,
                #          and the min-heap hands back its smallest value first
                mat[r][c] = heapq.heappop(diagonal_heaps[r - c])

        # LC expects the matrix itself back; it is sorted in place
        return mat


# V0-1
# IDEA : SAME GROUPING BY (r - c), BUT SORT EACH BUCKET ONCE + AN INDEX POINTER
#
#   V0's heap is only used to hand values out smallest first. Sorting each
#   bucket once and walking it with a per-key pointer does the same job with a
#   plain list - same bound, no heap.
#
#   e.g. mat = [[3,3],[2,1]] -> key 0: [3,1] -> sorted [1,3]
#        -> (0,0)=1, (1,1)=3
#
# time = O(m * n * log(min(m, n))), space = O(m * n)
class Solution2(object):
    def diagonalSort(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: List[List[int]]
        """
        if not mat or not mat[0]:
            return mat

        rows = len(mat)
        cols = len(mat[0])

        # diagonal key (r - c) -> every value on that diagonal
        diagonals = defaultdict(list)
        for r in range(rows):
            for c in range(cols):
                diagonals[r - c].append(mat[r][c])

        # each diagonal is at most min(m, n) long
        for key in diagonals:
            diagonals[key].sort()

        # next unused position in each sorted diagonal
        next_index = defaultdict(int)
        for r in range(rows):
            for c in range(cols):
                key = r - c
                # NOTE !!! row-major order reaches a diagonal's cells from
                #          top-left to bottom-right, i.e. smallest slot first
                mat[r][c] = diagonals[key][next_index[key]]
                next_index[key] += 1

        # LC expects the matrix itself back; it is sorted in place
        return mat


# V1
# IDEA : SORT ONE DIAGONAL AT A TIME, FROM ITS START CELL
#
#   every diagonal starts on the top row or the left column, so there are
#   exactly m + n - 1 start cells. walk each one down-right, collect its
#   values, sort them, then walk it again writing them back.
#
#   same time as V0, but only one diagonal is held at once, so extra space
#   is O(min(m, n)) instead of a copy of the whole matrix.
#   NOTE : the version to give when the interviewer asks to cut the space
#
# time = O(m * n * log(min(m, n))), space = O(min(m, n))
class Solution3(object):
    def diagonalSort(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: List[List[int]]
        """
        if not mat or not mat[0]:
            return mat

        rows = len(mat)
        cols = len(mat[0])

        # start cells: the whole left column, then the top row minus (0, 0)
        starts = []
        for r in range(rows):
            starts.append((r, 0))
        for c in range(1, cols):
            starts.append((0, c))

        for start_r, start_c in starts:
            self.sort_diagonal(mat, start_r, start_c)

        return mat

    def sort_diagonal(self, mat, start_r, start_c):
        """Sort the single diagonal that begins at (start_r, start_c) in place."""
        rows = len(mat)
        cols = len(mat[0])

        # collect the diagonal's values
        values = []
        r, c = start_r, start_c
        while r < rows and c < cols:
            values.append(mat[r][c])
            r += 1
            c += 1

        values.sort()

        # write them back along the same path
        r, c = start_r, start_c
        for val in values:
            mat[r][c] = val
            r += 1
            c += 1


# V2
# IDEA : COUNTING SORT PER DIAGONAL (values are bounded: 1 <= v <= 100)
#
#   same walk as V1, but the comparison sort is replaced by a counting sort
#   over the value range, which removes the log factor.
#   NOTE : only works because the constraints cap the values; learn V0 / V1
#          first and mention this as the follow-up
#
# time = O(m * n + (m + n) * K), space = O(K), K = 100 (value range)
class Solution4(object):
    MAX_VALUE = 100

    def diagonalSort(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: List[List[int]]
        """
        if not mat or not mat[0]:
            return mat

        rows = len(mat)
        cols = len(mat[0])

        starts = []
        for r in range(rows):
            starts.append((r, 0))
        for c in range(1, cols):
            starts.append((0, c))

        for start_r, start_c in starts:
            # count how many times each value appears on this diagonal
            counts = [0] * (self.MAX_VALUE + 1)
            r, c = start_r, start_c
            while r < rows and c < cols:
                counts[mat[r][c]] += 1
                r += 1
                c += 1

            # rewrite the diagonal, smallest value first
            r, c = start_r, start_c
            value = 0
            while r < rows and c < cols:
                # skip values that are used up
                while counts[value] == 0:
                    value += 1
                mat[r][c] = value
                counts[value] -= 1
                r += 1
                c += 1

        return mat
