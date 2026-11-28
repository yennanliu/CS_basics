"""

516. Longest Palindromic Subsequence
Medium

Given a string s, find the longest palindromic subsequence's length in s.

A subsequence is a sequence that can be derived from another sequence by
deleting some or no elements without changing the order of the remaining
elements.


Example 1:

Input: s = "bbbab"
Output: 4
Explanation: One possible longest palindromic subsequence is "bbbb".

Example 2:

Input: s = "cbbd"
Output: 2
Explanation: One possible longest palindromic subsequence is "bb".


Constraints:

1 <= s.length <= 1000
s consists only of lowercase English letters.

"""

# V0
# IDEA : INTERVAL DP (BOTTOM-UP, 2D TABLE)
#
#   look at the two ENDS of s[i..j]:
#     - if they match, both can sit on the outside of the best palindrome
#       inside, so the answer grows by 2;
#     - if they differ, at least one end is NOT in the answer -> drop either
#       end and keep the better result.
#
#   e.g. s = "bbbab" -> s[0] = 'b' == s[4] = 'b' -> 2 + LPS("bba") = 2 + 2 = 4
#
#   NOTE : brute force (try every subsequence) is O(2^n) -> times out at n = 1000.
#
"""

DP def
    (INTERVAL DP)

    dp[i][j]: length of the Longest Palindromic Subsequence within s[i..j]

DP eq

     if s[i] == s[j]:

        dp[i][j] = dp[i+1][j-1] + 2       # both ends join the palindrome

     else:

        dp[i][j] = max( dp[i+1][j], dp[i][j-1] )   # drop one end

     fill i DOWNWARD and j upward, so dp[i+1][*] is already known

     init: dp[i][i] = 1
     ans = dp[0][n-1]

"""
# time = O(n^2), space = O(n^2)
class Solution(object):
    def longestPalindromeSubseq(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        if n == 0:
            return 0

        # dp[i][j] = LPS length of s[i..j]; cells with i > j stay 0 (empty range)
        dp = [[0] * n for _ in range(n)]

        # NOTE !!! i runs from the END backwards: dp[i][j] reads row i+1,
        #          which must already be filled
        for i in range(n - 1, -1, -1):
            # a single character is a palindrome of length 1
            dp[i][i] = 1
            for j in range(i + 1, n):
                if s[i] == s[j]:
                    # both ends wrap the best palindrome strictly inside;
                    # when j == i + 1 the inside is empty and dp[i+1][j-1] is 0
                    dp[i][j] = dp[i + 1][j - 1] + 2
                else:
                    # one of the two ends is unused -> drop it
                    dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])

        return dp[0][n - 1]


# V0-1
# IDEA : INTERVAL DP, ROLLING 1D ARRAY (SAME RECURRENCE AS V0)
#
#   row i only reads row i+1 (below) and row i itself (to the left), so one
#   array is enough:
#     before updating dp[j], dp[j]     still holds dp[i+1][j]
#                            dp[j - 1] already holds dp[i][j-1]
#   the one value overwritten too early is dp[i+1][j-1] (the diagonal), so it
#   is saved in `prev_diagonal` before dp[j - 1] is replaced.
#
# time = O(n^2), space = O(n)
class Solution2(object):
    def longestPalindromeSubseq(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        if n == 0:
            return 0

        # dp[j] = LPS length of s[i..j] for the row i currently being filled
        dp = [0] * n

        for i in range(n - 1, -1, -1):
            dp[i] = 1
            # dp[i+1][i] is an empty range -> 0
            prev_diagonal = 0
            for j in range(i + 1, n):
                # dp[j] is about to change from dp[i+1][j] to dp[i][j];
                # keep the old value - it is the next j's diagonal
                below = dp[j]
                if s[i] == s[j]:
                    dp[j] = prev_diagonal + 2
                else:
                    dp[j] = max(below, dp[j - 1])
                prev_diagonal = below

        return dp[n - 1]


# V1
# IDEA : TOP-DOWN MEMOIZED RECURSION (SAME RECURRENCE, NATURAL TO DERIVE LIVE)
#
#   solve(i, j) = LPS of s[i..j], computed on demand and cached in `memo`.
#   it is how the recurrence is usually discovered in an interview; V0 is the
#   same table filled in an order that needs no recursion.
#
#   NOTE : recursion depth reaches n (1000 here) -> raise the recursion limit,
#          or prefer V0 when n is large.
#
# time = O(n^2), space = O(n^2)
import sys


class Solution3(object):
    def longestPalindromeSubseq(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        if n == 0:
            return 0

        # depth is at most n frames, plus headroom for the caller's stack
        sys.setrecursionlimit(max(sys.getrecursionlimit(), n + 100))

        # (i, j) -> LPS length of s[i..j]
        memo = {}

        def solve(i, j):
            """LPS length of s[i..j]; 0 for an empty range."""
            if i > j:
                return 0
            if i == j:
                return 1
            if (i, j) in memo:
                return memo[(i, j)]

            if s[i] == s[j]:
                result = solve(i + 1, j - 1) + 2
            else:
                result = max(solve(i + 1, j), solve(i, j - 1))

            memo[(i, j)] = result
            return result

        return solve(0, n - 1)


# V2
# IDEA : LPS(s) == LCS(s, reversed(s))
#
#   a palindrome reads the same backwards, so any palindromic subsequence of s
#   is also a subsequence of reversed(s) -> it is a common subsequence.
#   the converse also holds for the LONGEST one (a known result), so the
#   classic LCS table gives the answer directly.
#
#   useful when LCS is already memorised; V0 is the more direct derivation.
#
# time = O(n^2), space = O(n^2)
class Solution4(object):
    def longestPalindromeSubseq(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        if n == 0:
            return 0

        # build the reversed string with an explicit loop
        reversed_chars = []
        for idx in range(n - 1, -1, -1):
            reversed_chars.append(s[idx])
        t = "".join(reversed_chars)

        # lcs[i][j] = LCS length of s[:i] and t[:j]; row/col 0 = empty prefix
        lcs = [[0] * (n + 1) for _ in range(n + 1)]

        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if s[i - 1] == t[j - 1]:
                    # the matching chars extend the LCS of both shorter prefixes
                    lcs[i][j] = lcs[i - 1][j - 1] + 1
                else:
                    # drop the last char of one of the two prefixes
                    lcs[i][j] = max(lcs[i - 1][j], lcs[i][j - 1])

        return lcs[n][n]
