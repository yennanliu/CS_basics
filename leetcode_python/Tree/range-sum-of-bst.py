"""

938. Range Sum of BST
Easy

Given the root node of a binary search tree and two integers low and high,
return the sum of values of all nodes with a value in the inclusive range
[low, high].

Example 1:

https://assets.leetcode.com/uploads/2020/11/05/bst1.jpg

Input: root = [10,5,15,3,7,null,18], low = 7, high = 15
Output: 32
Explanation: Nodes 7, 10, and 15 are in the range [7, 15]. 7 + 10 + 15 = 32.

Example 2:

https://assets.leetcode.com/uploads/2020/11/05/bst2.jpg

Input: root = [10,5,15,3,7,13,18,1,null,6], low = 6, high = 10
Output: 23
Explanation: Nodes 6, 7, and 10 are in the range [6, 10]. 6 + 7 + 10 = 23.

Constraints:

The number of nodes in the tree is in the range [1, 2 * 10^4].
1 <= Node.val <= 10^5
1 <= low <= high <= 10^5
All Node.val are unique.

"""

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# V0
# IDEA : RECURSIVE DFS, PRUNED BY THE BST PROPERTY
#
#   in a BST everything in node.left is < node.val and everything in
#   node.right is > node.val, so at each node:
#     - node.val < low  -> node AND its whole left subtree are too small:
#                          only the right subtree can contribute
#     - node.val > high -> node AND its whole right subtree are too big:
#                          only the left subtree can contribute
#     - otherwise       -> count node.val, and both sides may still hold
#                          in-range values
#
#   e.g. root = [10,5,15,3,7,null,18], [7, 15]
#        10 in range -> +10, go both ways
#        5 < 7       -> skip 5 and 3, go right to 7 -> +7
#        15 in range -> +15; 18 > 15 -> skip it
#        total = 32
#
#   NOTE : a plain DFS that visits every node is also O(n) and passes;
#          the pruning is what an interviewer wants you to use the BST for.
#
# time = O(n), space = O(h), h = tree height (recursion stack)
#   (worst case every node is visited; with pruning it is
#    O(h + k) for k nodes in range on a balanced tree)
class Solution(object):
    def rangeSumBST(self, root, low, high):
        """
        :type root: TreeNode
        :type low: int
        :type high: int
        :rtype: int
        """
        # empty subtree contributes nothing
        if root is None:
            return 0

        # NOTE !!! too small: the left subtree is even smaller, skip it
        if root.val < low:
            return self.rangeSumBST(root.right, low, high)

        # too big: the right subtree is even bigger, skip it
        if root.val > high:
            return self.rangeSumBST(root.left, low, high)

        # in range: count this node, then both subtrees may still contribute
        left_sum = self.rangeSumBST(root.left, low, high)
        right_sum = self.rangeSumBST(root.right, low, high)
        return root.val + left_sum + right_sum


# V1
# IDEA : ITERATIVE DFS WITH AN EXPLICIT STACK (SAME PRUNING)
#
#   same three cases as V0, but the stack replaces the call stack, so a
#   skewed tree of 2 * 10^4 nodes cannot hit Python's recursion limit.
#   a child is pushed only if it can still hold an in-range value:
#     - left child  only when node.val > low  (left side holds smaller values)
#     - right child only when node.val < high (right side holds larger values)
#
# time = O(n), space = O(h)
class Solution2(object):
    def rangeSumBST(self, root, low, high):
        """
        :type root: TreeNode
        :type low: int
        :type high: int
        :rtype: int
        """
        if root is None:
            return 0

        total = 0
        stack = [root]

        while stack:
            node = stack.pop()

            if low <= node.val <= high:
                total += node.val

            # smaller values live on the left: worth visiting only if
            # something smaller than node.val can still be >= low
            if node.left is not None and node.val > low:
                stack.append(node.left)

            # larger values live on the right: worth visiting only if
            # something larger than node.val can still be <= high
            if node.right is not None and node.val < high:
                stack.append(node.right)

        return total
