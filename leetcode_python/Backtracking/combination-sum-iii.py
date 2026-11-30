"""

216. Combination Sum III
Medium

Find all valid combinations of k numbers that sum up to n such that the following conditions are true:

Only numbers 1 through 9 are used.
Each number is used at most once.

Return a list of all possible valid combinations. The list must not contain the same combination twice, and the combinations may be returned in any order.

Example 1:

Input: k = 3, n = 7
Output: [[1,2,4]]
Explanation:
1 + 2 + 4 = 7
There are no other valid combinations.

Example 2:

Input: k = 3, n = 9
Output: [[1,2,6],[1,3,5],[2,3,4]]
Explanation:
1 + 2 + 6 = 9
1 + 3 + 5 = 9
2 + 3 + 4 = 9
There are no other valid combinations.

Example 3:

Input: k = 4, n = 1
Output: []
Explanation: There are no valid combinations.
Using 4 different numbers in the range [1,9], the smallest sum we can get is 1+2+3+4 = 10 and since 10 > 1, there are no valid combination.

Constraints:

2 <= k <= 9
1 <= n <= 60

"""

# V0
# IDEA : BACKTRACKING (PICK DIGITS IN INCREASING ORDER)
#
#   Build each combination one digit at a time, always choosing a digit LARGER
#   than the last one picked. Increasing order means every set is generated
#   exactly once ([1,2,4] but never [2,1,4]), so no dedupe is needed, and it
#   also enforces "each number used at most once".
#
#   Prune: digits are tried in increasing order, so once a digit exceeds the
#   remaining sum, every later digit does too -> break out of the loop.
#
#   e.g. k = 3, n = 7 : [1] -> [1,2] -> [1,2,3] sum 6 != 7, [1,2,4] sum 7 OK
#
# time = O(k * C(9, k)), space = O(k)
#   (at most C(9, k) leaves, each copied in O(k); recursion depth is k)


class Solution(object):
    def combinationSum3(self, k, n):
        """
        :type k: int
        :type n: int
        :rtype: List[List[int]]
        """
        result = []
        self.backtrack(1, k, n, [], result)
        return result

    def backtrack(self, start, k, remaining, path, result):
        """Extend `path` with digits >= start until it holds k digits summing to n."""
        # base case: k digits chosen -> valid only if they used up the sum exactly
        if len(path) == k:
            if remaining == 0:
                result.append(list(path))   # copy: path keeps changing after this
            return

        for digit in range(start, 10):
            # NOTE !!! digits only grow from here, so if this one is too big,
            #          every later one is too -> stop, not just skip
            if digit > remaining:
                break

            path.append(digit)
            # next digit must be strictly larger -> start from digit + 1
            self.backtrack(digit + 1, k, remaining - digit, path, result)
            path.pop()                      # undo the choice before trying the next digit


# V1
# IDEA : BITMASK ENUMERATION OVER ALL SUBSETS OF 1..9
#
#   There are only 9 candidate digits, so there are just 2^9 = 512 subsets.
#   Bit i of `mask` set means digit (i + 1) is in the subset. Check every
#   subset: keep it if it has exactly k digits that sum to n.
#
#   e.g. mask = 0b000001011 -> bits 0, 1, 3 -> digits [1, 2, 4]
#
#   Fine here because the search space is a fixed 512; backtracking (V0) is
#   the answer to give in an interview, since it generalises to larger inputs.
#
# time = O(2^9 * 9), space = O(9) per subset (excluding the output)


class Solution2(object):
    def combinationSum3(self, k, n):
        """
        :type k: int
        :type n: int
        :rtype: List[List[int]]
        """
        NUM_DIGITS = 9
        result = []

        for mask in range(1 << NUM_DIGITS):          # 1 << 9 == 512 subsets
            digits = []
            total = 0
            for bit in range(NUM_DIGITS):
                # is bit `bit` set? -> digit (bit + 1) is in this subset
                if mask & (1 << bit):
                    digit = bit + 1
                    digits.append(digit)
                    total += digit

            if len(digits) == k and total == n:
                result.append(digits)

        return result
