"""

312. Burst Balloons
Hard

You are given n balloons, indexed from 0 to n - 1. Each balloon is painted
with a number on it represented by an array nums. You are asked to burst all
the balloons.

If you burst the ith balloon, you will get nums[i - 1] * nums[i] * nums[i + 1]
coins. If i - 1 or i + 1 goes out of bounds of the array, then treat it as if
there is a balloon with a 1 painted on it.

Return the maximum coins you can collect by bursting the balloons wisely.


Example 1:

Input: nums = [3,1,5,8]
Output: 167
Explanation:
nums = [3,1,5,8] --> [3,5,8] --> [3,8] --> [8] --> []
coins =  3*1*5    +   3*5*8   +  1*3*8  + 1*8*1 = 167

Example 2:

Input: nums = [1,5]
Output: 10


Constraints:

n == nums.length
1 <= n <= 300
0 <= nums[i] <= 100

"""

# V0
# IDEA : INTERVAL DP, THINK IN REVERSE (WHICH BALLOON BURSTS LAST)
#
#   choosing the FIRST balloon to burst does not split the problem: its two
#   neighbours become adjacent, so the left and right parts still interact.
#
#   choosing the LAST balloon k to burst in the open range (left, right) does:
#     - while the balloons in (left, k) burst, k is still standing, so their
#       neighbours never cross k -> (left, k) is an independent subproblem;
#     - same for (k, right);
#     - when k finally bursts, everything between left and right is gone, so
#       its neighbours are exactly `left` and `right`:
#         coins = vals[left] * vals[k] * vals[right]
#
#   pad both ends with a 1 so every balloon always has two neighbours.
#
#   e.g. nums = [3,1,5,8] -> vals = [1,3,1,5,8,1]; the best last balloon of
#        the whole range is 8: 1*8*1 + best(1..5 with right wall 8) = 167
#
#   NOTE : brute force (try every bursting order) is O(n!) -> times out.
#
"""

DP def
    (INTERVAL DP, OPEN INTERVAL)

    dp[left][right]: max coins from bursting EVERY balloon strictly between
                     left and right (left and right themselves stay)

DP eq

    dp[left][right] = max over left < k < right of
                      dp[left][k] + vals[left] * vals[k] * vals[right] + dp[k][right]

    fill by increasing gap = right - left, so both halves are already known

    init: dp[left][left + 1] = 0      # nothing in between
    ans = dp[0][n + 1]

"""
# time = O(n^3), space = O(n^2)
class Solution(object):
    def maxCoins(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0

        # pad with a virtual 1 on each side: bursting next to an edge
        # multiplies by 1, exactly as the problem says
        vals = [1] + nums + [1]
        size = len(vals)

        # dp[left][right] = best coins for the open range (left, right);
        # adjacent pairs (gap 1) have nothing inside, so they stay 0
        dp = [[0] * size for _ in range(size)]

        # NOTE !!! iterate by GAP, not by left: dp[left][k] and dp[k][right]
        #          are shorter ranges, so they must be filled first
        for gap in range(2, size):
            for left in range(0, size - gap):
                right = left + gap
                best = 0
                # try every balloon k as the LAST one burst inside (left, right)
                for k in range(left + 1, right):
                    coins = (dp[left][k]
                             + vals[left] * vals[k] * vals[right]
                             + dp[k][right])
                    if coins > best:
                        best = coins
                dp[left][right] = best

        return dp[0][size - 1]


# V1
# IDEA : TOP-DOWN MEMOIZED RECURSION (SAME RECURRENCE AS V0)
#
#   solve(left, right) = best coins for the open range (left, right), computed
#   on demand and cached in `memo`. it is how the "last balloon" recurrence is
#   usually found live; V0 is the same table filled without recursion.
#
#   NOTE : recursion depth reaches n + 1 (301 here), under Python's default
#          limit of 1000 -> safe at these constraints.
#
# time = O(n^3), space = O(n^2)
class Solution2(object):
    def maxCoins(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0

        vals = [1] + nums + [1]
        # (left, right) -> best coins for the open range (left, right)
        memo = {}

        def solve(left, right):
            """Max coins from bursting every balloon strictly between left and right."""
            # base case: no balloon in between
            if left + 1 == right:
                return 0
            if (left, right) in memo:
                return memo[(left, right)]

            best = 0
            for k in range(left + 1, right):
                # k bursts last: its neighbours are then left and right
                coins = (solve(left, k)
                         + vals[left] * vals[k] * vals[right]
                         + solve(k, right))
                if coins > best:
                    best = coins

            memo[(left, right)] = best
            return best

        return solve(0, len(vals) - 1)
