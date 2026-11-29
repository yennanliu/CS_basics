"""

769. Max Chunks To Make Sorted
Medium

You are given an integer array arr of length n that represents a permutation
of the integers in the range [0, n - 1].

We split arr into some number of chunks (i.e., partitions), and individually
sort each chunk. After concatenating them, the result should equal the sorted
array.

Return the largest number of chunks we can make to sort the array.

Example 1:

Input: arr = [4,3,2,1,0]
Output: 1
Explanation:
Splitting into two or more chunks will not return the required result.
For example, splitting into [4, 3], [2, 1, 0] will result in [3, 4, 0, 1, 2],
which isn't sorted.

Example 2:

Input: arr = [1,0,2,3,4]
Output: 4
Explanation:
We can split into two chunks, such as [1, 0], [2, 3, 4].
However, splitting into [1, 0], [2], [3], [4] is the highest number of chunks
possible.

Constraints:

n == arr.length
1 <= n <= 10
0 <= arr[i] < n
All the elements of arr are unique.

"""

# V0
# IDEA : GREEDY, PREFIX MAX == INDEX
#
#   arr is a permutation of 0..n-1, so the sorted array is [0, 1, ..., n-1]
#   and value v must end up at index v.
#
#   a chunk may end at index i exactly when arr[0..i] holds the values
#   0..i (in any order): sorting each chunk then puts them all in place,
#   and nothing to the right has to move left past the cut.
#
#   arr[0..i] is i + 1 distinct values in [0, n-1], so it equals {0..i}
#   exactly when its largest value is i:
#       max(arr[0..i]) == i   <=>   we can cut after index i
#
#   cutting at every such i is optimal: each cut is independent of the others.
#
#   e.g. arr = [1,0,2,3,4]
#        i=0 max=1 no | i=1 max=1 cut | i=2 max=2 cut | i=3 cut | i=4 cut -> 4
#
# time = O(n), space = O(1)
class Solution(object):
    def maxChunksToSorted(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        if not arr:
            return 0

        chunks = 0
        prefix_max = -1

        for i in range(len(arr)):
            if arr[i] > prefix_max:
                prefix_max = arr[i]

            # NOTE !!! arr[0..i] is exactly {0..i} -> safe to end a chunk here
            if prefix_max == i:
                chunks += 1

        return chunks


# V1
# IDEA : PREFIX SUM == SUM OF 0..i
#
#   same cut condition as V0, tested with sums instead of the max:
#   i + 1 distinct non-negative values sum to 0 + 1 + ... + i only when they
#   are exactly {0..i} (any other choice swaps a small value for a bigger one).
#
#   e.g. arr = [1,0,2] -> prefix sums 1, 1, 3 vs target 0, 1, 3 -> cuts at 1, 2
#
# time = O(n), space = O(1)
class Solution2(object):
    def maxChunksToSorted(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        if not arr:
            return 0

        chunks = 0
        prefix_sum = 0
        target_sum = 0   # 0 + 1 + ... + i, the sum the sorted prefix would have

        for i in range(len(arr)):
            prefix_sum += arr[i]
            target_sum += i
            if prefix_sum == target_sum:
                chunks += 1

        return chunks


# V2
# IDEA : MONOTONIC STACK OF CHUNK MAXIMUMS
#
#   the stack holds one entry per chunk: that chunk's max, increasing from
#   bottom to top (every value in a later chunk must be larger).
#
#   for each value:
#     - larger than the top -> it starts a new chunk on its own
#     - smaller than the top -> it must be sorted into an earlier chunk, so
#       pop and MERGE every chunk whose max is bigger than it; the merged
#       chunk keeps the largest max seen
#
#   the stack size at the end is the answer.
#
#   NOTE : more code than V0, but it does not need the permutation property,
#          so it is the solution that also solves LC 768 (duplicates, any values).
#
# time = O(n), space = O(n)
class Solution3(object):
    def maxChunksToSorted(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        if not arr:
            return 0

        chunk_maxes = []

        for value in arr:
            if not chunk_maxes or value > chunk_maxes[-1]:
                # every earlier chunk is smaller: value opens its own chunk
                chunk_maxes.append(value)
                continue

            # value belongs inside an earlier chunk: merge every chunk whose
            # max is larger than value into one, keeping the largest max
            merged_max = chunk_maxes.pop()
            while chunk_maxes and chunk_maxes[-1] > value:
                chunk_maxes.pop()
            chunk_maxes.append(merged_max)

        return len(chunk_maxes)
