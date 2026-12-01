"""

456. 132 Pattern
Medium

Given an array of n integers nums, a 132 pattern is a subsequence of three integers nums[i], nums[j] and nums[k] such that i < j < k and nums[i] < nums[k] < nums[j].

Return true if there is a 132 pattern in nums, otherwise, return false.

Example 1:

Input: nums = [1,2,3,4]
Output: false
Explanation: There is no 132 pattern in the sequence.

Example 2:

Input: nums = [3,1,4,2]
Output: true
Explanation: There is a 132 pattern in the sequence: [1, 4, 2].

Example 3:

Input: nums = [-1,3,2,0]
Output: true
Explanation: There are three 132 patterns in the sequence: [-1, 3, 2], [-1, 3, 0] and [-1, 2, 0].

Constraints:

n == nums.length
1 <= n <= 2 * 10^5
-10^9 <= nums[i] <= 10^9

"""

# V0
# IDEA : MONOTONIC STACK, SCAN RIGHT -> LEFT
#
#   Name the three values by their role: nums[i] = "1", nums[j] = "3",
#   nums[k] = "2", with i < j < k and "1" < "2" < "3".
#
#   Walk from the right. The stack holds candidates for "3", decreasing
#   from bottom to top. When nums[i] is bigger than the stack top, every
#   popped value sat to the RIGHT of nums[i] and is SMALLER than it, so
#   nums[i] is a valid "3" and the popped value a valid "2". Keep the
#   largest such "2" in `two_value`. Pops come out in increasing order, so the
#   last value popped is the largest.
#
#   Any later (further left) number smaller than `two_value` is the "1"
#   -> pattern found. A bigger `two_value` only makes that easier, so we never
#   need an older, smaller one.
#
#   e.g. nums = [3,1,4,2]
#        2 -> stack [2]
#        4 -> pop 2 (two_value = 2), stack [4]
#        1 -> 1 < two_value 2 -> True ([1, 4, 2])
#
#   (Brute force tries every i < j < k: O(n^3), TLE at n = 2 * 10^5.)
#
#   ref: https://blog.csdn.net/fuxuemingzhu/article/details/81869398
#
# time = O(n), space = O(n)


class Solution(object):
    def find132pattern(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        # a pattern needs three numbers
        if len(nums) < 3:
            return False

        # best "2" found so far: some bigger "3" sits to its left
        two_value = float('-inf')
        # candidates for "3", decreasing from bottom to top
        stack = []

        for i in range(len(nums) - 1, -1, -1):
            current = nums[i]

            # current is smaller than a valid "2" -> it is the "1"
            if current < two_value:
                return True

            # NOTE !!! everything smaller than current, to its right, can be
            #          a "2" under current as the "3"; the last pop is the largest
            while stack and stack[-1] < current:
                two_value = stack.pop()

            stack.append(current)

        return False


# V1
# IDEA : PREFIX MIN + MONOTONIC STACK (LC editorial)
#
#   Fix the middle element nums[j] as the "3". The best "1" for it is the
#   smallest value to its left: prefix_min[j]. Then we need some "2" to the
#   right of j with prefix_min[j] < "2" < nums[j].
#
#   Scan j from right to left with a stack of values seen to the right.
#   prefix_min only grows as j moves right, so a value <= prefix_min[j] can
#   never be a "2" for this j OR for any j further left -> pop it for good.
#   After popping, the top is the smallest value > prefix_min[j]; it is a
#   valid "2" if it is also < nums[j].
#
#   Worth knowing because the "fix the middle, best partner on each side"
#   framing carries over to other triplet problems. V0 is the shorter one to
#   write in an interview.
#
# time = O(n), space = O(n)
class Solution2(object):
    def find132pattern(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        n = len(nums)
        if n < 3:
            return False

        # prefix_min[j] = smallest value in nums[0..j], the best "1" for j
        prefix_min = [0] * n
        prefix_min[0] = nums[0]
        for j in range(1, n):
            prefix_min[j] = min(prefix_min[j - 1], nums[j])

        # values to the right of j that may still serve as a "2"
        stack = []
        for j in range(n - 1, -1, -1):
            # nums[j] must be strictly bigger than its "1" to be a "3"
            if nums[j] <= prefix_min[j]:
                continue

            # too small to be a "2" for this j, or for any j further left
            while stack and stack[-1] <= prefix_min[j]:
                stack.pop()

            # the top is now > "1"; it works if it is also < "3"
            if stack and stack[-1] < nums[j]:
                return True

            stack.append(nums[j])

        return False
