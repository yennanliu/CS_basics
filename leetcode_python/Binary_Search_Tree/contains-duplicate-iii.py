"""

220. Contains Duplicate III
Hard

You are given an integer array nums and two integers indexDiff and valueDiff.

Find a pair of indices (i, j) such that:

i != j,
abs(i - j) <= indexDiff.
abs(nums[i] - nums[j]) <= valueDiff, and

Return true if such pair exists or false otherwise.

Example 1:

Input: nums = [1,2,3,1], indexDiff = 3, valueDiff = 0
Output: true
Explanation: We can choose (i, j) = (0, 3).
We satisfy the three conditions:
i != j --> 0 != 3
abs(i - j) <= indexDiff --> abs(0 - 3) <= 3
abs(nums[i] - nums[j]) <= valueDiff --> abs(1 - 1) <= 0

Example 2:

Input: nums = [1,5,9,1,5,9], indexDiff = 2, valueDiff = 3
Output: false
Explanation: After trying all the possible pairs (i, j), we cannot satisfy the three conditions, so we return false.

Constraints:

2 <= nums.length <= 10^5
-10^9 <= nums[i] <= 10^9
1 <= indexDiff <= nums.length
0 <= valueDiff <= 10^9

"""

# V0
# IDEA : BUCKETING (bucket width = valueDiff + 1) OVER A SLIDING WINDOW OF indexDiff
#
#   Two values in the SAME bucket of width w = valueDiff + 1 differ by at most
#   valueDiff, so landing in an occupied bucket is an immediate hit. A match can
#   otherwise only sit in the two NEIGHBOURING buckets, so each value checks 3
#   buckets, never the whole window. Because a second value in the same bucket
#   returns True at once, every bucket holds at most ONE value: a plain dict.
#   The window keeps only the last indexDiff indices, so the index condition holds
#   for anything still in the dict.
#
#   e.g. valueDiff = 3 -> width 4 -> 1, 2 in bucket 0; 5 in bucket 1; 9 in bucket 2
#        nums = [1,5,9,1,5,9], indexDiff = 2:
#        i=3 val 1: bucket 0 is empty (the 1 at i=0 left the window), neighbour
#        bucket 1 holds 5 but |1 - 5| = 4 > 3 -> no hit ... every step -> False
#
#   brute force (every pair within indexDiff) is O(n * indexDiff) and times out.
#
# time = O(n), space = O(min(n, indexDiff))
class Solution(object):
    def containsNearbyAlmostDuplicate(self, nums, indexDiff, valueDiff):
        """
        :type nums: List[int]
        :type indexDiff: int
        :type valueDiff: int
        :rtype: bool
        """
        if indexDiff <= 0 or valueDiff < 0:
            return False

        width = valueDiff + 1
        # bucket id -> the one value currently in that bucket (inside the window)
        buckets = {}

        for i in range(len(nums)):
            val = nums[i]
            # NOTE !!! Python's // floors, so -1 // 4 == -1 and negatives land in
            #          their own bucket rather than sharing bucket 0 with 0..3
            bucket_id = val // width

            # same bucket: the difference is at most width - 1 == valueDiff
            if bucket_id in buckets:
                return True

            # neighbouring buckets: may or may not be close enough, so compare
            left_neighbour = buckets.get(bucket_id - 1)
            if left_neighbour is not None and val - left_neighbour <= valueDiff:
                return True
            right_neighbour = buckets.get(bucket_id + 1)
            if right_neighbour is not None and right_neighbour - val <= valueDiff:
                return True

            buckets[bucket_id] = val

            # slide the window: index i - indexDiff is now too far from i + 1
            if i >= indexDiff:
                oldest = nums[i - indexDiff]
                del buckets[oldest // width]

        return False


# V1
# IDEA : SLIDING WINDOW KEPT SORTED + BINARY SEARCH (Python's stand-in for a TreeSet)
#
#   Keep the last indexDiff values in sorted order. For the current value, the only
#   candidate that matters is the SMALLEST window value >= val - valueDiff (the
#   ceiling); if it is also <= val + valueDiff, the pair exists. This is the Java
#   TreeSet.ceiling() solution; bisect_left on a sorted list finds the same element.
#
#   e.g. window = [1, 5], val = 9, valueDiff = 3 -> ceiling(6) = none -> no hit
#
# NOTE : easier to come up with live than V0, but a plain list pays O(indexDiff) per
#        insort/remove (element shifts). With sortedcontainers.SortedList (available
#        on LC) each step is O(log indexDiff) -> O(n log k) overall.
# time = O(n * k) with a plain list (O(n log k) with SortedList), space = O(k)
#        k = min(n, indexDiff)
import bisect


class Solution2(object):
    def containsNearbyAlmostDuplicate(self, nums, indexDiff, valueDiff):
        """
        :type nums: List[int]
        :type indexDiff: int
        :type valueDiff: int
        :rtype: bool
        """
        if indexDiff <= 0 or valueDiff < 0:
            return False

        # the last indexDiff values, always sorted ascending
        window = []

        for i in range(len(nums)):
            val = nums[i]

            # smallest window value >= val - valueDiff
            pos = bisect.bisect_left(window, val - valueDiff)
            if pos < len(window) and window[pos] <= val + valueDiff:
                return True

            bisect.insort(window, val)

            # slide the window: drop the value that is now indexDiff + 1 away
            if i >= indexDiff:
                oldest = nums[i - indexDiff]
                window.pop(bisect.bisect_left(window, oldest))

        return False
