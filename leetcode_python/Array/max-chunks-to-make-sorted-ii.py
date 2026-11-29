"""

768. Max Chunks To Make Sorted II
Hard

You are given an integer array arr.

We split arr into some number of chunks (i.e., partitions), and individually
sort each chunk. After concatenating them, the result should equal the sorted
array.

Return the largest number of chunks we can make to sort the array.

Example 1:

Input: arr = [5,4,3,2,1]
Output: 1
Explanation:
Splitting into two or more chunks will not return the required result.
For example, splitting into [5, 4], [3, 2, 1] will result in [4, 5, 1, 2, 3],
which isn't sorted.

Example 2:

Input: arr = [2,1,3,4,4]
Output: 4
Explanation:
We can split into two chunks, such as [2, 1], [3, 4, 4].
However, splitting into [2, 1], [3], [4], [4] is the highest number of chunks
possible.

Constraints:

1 <= arr.length <= 2000
0 <= arr[i] <= 10^8

"""

# V0
# IDEA : PREFIX MAX vs SUFFIX MIN
#
#   a cut between index i and i + 1 is safe exactly when every value on the
#   left is <= every value on the right:
#       max(arr[0..i]) <= min(arr[i+1..n-1])
#   then sorting each side separately already puts the left side first.
#   if some left value were bigger than some right value, the two would have
#   to swap sides in the sorted array, and no chunk can carry them across.
#
#   every safe cut can be taken at once (each is independent), so
#       answer = 1 + number of safe cuts
#
#   NOTE : LC 769's "prefix max == index" needs a permutation of 0..n-1;
#          here values repeat and are arbitrary, so compare against the
#          suffix min instead.
#
#   e.g. arr = [2,1,3,4,4]
#        prefix_max = [2,2,3,4,4]
#        suffix_min = [1,1,3,4,4]
#        cut after i: prefix_max[i] <= suffix_min[i+1] -> i = 1, 2, 3 -> 3 cuts -> 4
#
# time = O(n), space = O(n)
class Solution(object):
    def maxChunksToSorted(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        if not arr:
            return 0

        n = len(arr)

        # suffix_min[i] = smallest value in arr[i..n-1]
        suffix_min = [0] * n
        suffix_min[n - 1] = arr[n - 1]
        for i in range(n - 2, -1, -1):
            suffix_min[i] = min(arr[i], suffix_min[i + 1])

        # the last chunk always exists; count every safe cut on top of it
        chunks = 1
        prefix_max = arr[0]
        for i in range(n - 1):
            if arr[i] > prefix_max:
                prefix_max = arr[i]

            # NOTE !!! <= not < : equal values may sit on either side of a cut
            if prefix_max <= suffix_min[i + 1]:
                chunks += 1

        return chunks


# V1
# IDEA : MONOTONIC STACK OF CHUNK MAXIMUMS
#
#   the stack holds one entry per chunk: that chunk's max, non-decreasing
#   from bottom to top.
#
#   for each value:
#     - >= the top -> it can start a new chunk on its own
#     - <  the top -> it must be sorted into an earlier chunk, so pop and
#       MERGE every chunk whose max is bigger than it; the merged chunk keeps
#       the largest max seen
#
#   the stack size at the end is the answer. one pass, no extra array, and
#   it is the same code that solves LC 769.
#
#   e.g. arr = [2,1,3,4,4]
#        2 -> [2] | 1 < 2 merge -> [2] | 3 -> [2,3] | 4 -> [2,3,4] | 4 -> [2,3,4,4] -> 4
#
# time = O(n), space = O(n)   (each value is pushed and popped at most once)
class Solution2(object):
    def maxChunksToSorted(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        if not arr:
            return 0

        chunk_maxes = []

        for value in arr:
            if not chunk_maxes or value >= chunk_maxes[-1]:
                # nothing before is larger: value opens its own chunk
                chunk_maxes.append(value)
                continue

            # value belongs inside an earlier chunk: merge every chunk whose
            # max is larger than value into one, keeping the largest max
            merged_max = chunk_maxes.pop()
            while chunk_maxes and chunk_maxes[-1] > value:
                chunk_maxes.pop()
            chunk_maxes.append(merged_max)

        return len(chunk_maxes)


# V2
# IDEA : COMPARE WITH THE SORTED ARRAY, COUNT THE DIFFERENCE
#
#   a cut after index i is safe exactly when arr[0..i] holds the same
#   multiset of values as sorted(arr)[0..i]. track the difference between
#   the two prefixes in a counter: +1 for each value seen in arr, -1 for each
#   value seen in the sorted array, and drop a key when it reaches 0.
#   when the counter is empty, the two prefixes match -> one more chunk.
#
#   NOTE : O(n log n) because of the sort; easy to reason about, but V0 / V1
#          are the answers an interviewer expects for a Hard.
#
# time = O(n log n), space = O(n)
class Solution3(object):
    def maxChunksToSorted(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        if not arr:
            return 0

        sorted_arr = sorted(arr)
        # value -> (count in arr prefix) - (count in sorted prefix); zeros removed
        diff = {}
        chunks = 0

        for i in range(len(arr)):
            # one more of arr[i] on the original side
            self._add(diff, arr[i], 1)
            # one more of sorted_arr[i] on the sorted side
            self._add(diff, sorted_arr[i], -1)

            # prefixes hold the same values -> safe to cut here
            if not diff:
                chunks += 1

        return chunks

    def _add(self, diff, value, delta):
        """Shift value's count by delta, removing it once it balances to 0."""
        diff[value] = diff.get(value, 0) + delta
        if diff[value] == 0:
            del diff[value]
