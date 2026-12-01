"""

1361. Validate Binary Tree Nodes
Medium

You have n binary tree nodes numbered from 0 to n - 1 where node i has two
children leftChild[i] and rightChild[i], return true if and only if all the
given nodes form exactly one valid binary tree.

If node i has no left child then leftChild[i] will equal -1, similarly for the
right child.

Note that the nodes have no values and that we only use the node numbers in
this problem.

Example 1:

Input: n = 4, leftChild = [1,-1,3,-1], rightChild = [2,-1,-1,-1]

Output: true

Example 2:

Input: n = 4, leftChild = [1,-1,3,-1], rightChild = [2,3,-1,-1]

Output: false

Example 3:

Input: n = 2, leftChild = [1,0], rightChild = [-1,-1]

Output: false

Constraints:

n == leftChild.length == rightChild.length
1 <= n <= 10^4
-1 <= leftChild[i], rightChild[i] <= n - 1

"""

# V0
# IDEA : IN-DEGREE -> FIND THE ROOT -> BFS FROM ROOT, COUNT REACHED NODES
#
#   A valid binary tree has exactly three properties:
#     1. every node has at most ONE parent (in-degree <= 1)
#     2. exactly ONE node has no parent -> that node is the root
#     3. every node is reachable from the root (one component, no cycle)
#
#   1 + 2 alone are not enough: a separate cycle (1 -> 2 -> 1) next to a valid
#   tree keeps every in-degree <= 1 and still has one root. So after finding
#   the root, BFS from it: the input is a tree iff the BFS reaches all n nodes.
#   (With in-degree <= 1, BFS from the root can never revisit a node, so a
#    cycle can only hide in a part the root does not reach.)
#
#   e.g. n = 4, left = [1,-1,3,-1], right = [2,3,-1,-1]
#        -> node 3 has parents 1 and 2 -> in-degree 2 -> false
#
# time = O(n), space = O(n)
from collections import deque


class Solution(object):
    def validateBinaryTreeNodes(self, n, leftChild, rightChild):
        """
        :type n: int
        :type leftChild: List[int]
        :type rightChild: List[int]
        :rtype: bool
        """
        # in_degree[i] = how many nodes claim i as a child
        in_degree = [0] * n
        for node in range(n):
            for child in (leftChild[node], rightChild[node]):
                if child == -1:
                    continue
                in_degree[child] += 1
                # a node with two parents can never be in a tree
                if in_degree[child] > 1:
                    return False

        # the root is the ONE node nobody points to
        root = -1
        for node in range(n):
            if in_degree[node] == 0:
                # NOTE !!! two parentless nodes = two separate trees
                if root != -1:
                    return False
                root = node

        # every node has a parent -> the whole graph is one big cycle
        if root == -1:
            return False

        # BFS from the root: a tree reaches every node exactly once
        visited = [False] * n
        visited[root] = True
        reached = 1
        queue = deque([root])
        while queue:
            node = queue.popleft()
            for child in (leftChild[node], rightChild[node]):
                if child == -1 or visited[child]:
                    continue
                visited[child] = True
                reached += 1
                queue.append(child)

        # fewer than n -> some nodes sit in a cycle the root cannot reach
        return reached == n


# V1
# IDEA : UNION FIND
#
#   Read every (parent -> child) edge once and reject the two ways an edge
#   can break a tree:
#     - the child already has a parent             -> two parents
#     - parent and child are already connected     -> the edge closes a cycle
#   Each accepted edge merges two components into one. A tree on n nodes has
#   exactly n - 1 edges, so it ends with exactly ONE component.
#
#   Good to know: it never needs to find the root, and it is the same
#   "n - 1 edges, no cycle, one component" check as LC 261 Graph Valid Tree.
#
# time = O(n * alpha(n)) ~ O(n), space = O(n)
class Solution2(object):
    def validateBinaryTreeNodes(self, n, leftChild, rightChild):
        """
        :type n: int
        :type leftChild: List[int]
        :type rightChild: List[int]
        :rtype: bool
        """
        parent_of = list(range(n))       # union-find parent pointers
        has_parent = [False] * n         # tree parent already assigned?
        components = n

        for node in range(n):
            for child in (leftChild[node], rightChild[node]):
                if child == -1:
                    continue
                # a node may be claimed as a child only once
                if has_parent[child]:
                    return False
                has_parent[child] = True

                root_a = self._find(parent_of, node)
                root_b = self._find(parent_of, child)
                # already connected -> this edge closes a cycle
                if root_a == root_b:
                    return False
                parent_of[root_b] = root_a
                components -= 1

        # a tree is exactly one connected component
        return components == 1

    def _find(self, parent_of, node):
        """Return node's component root, compressing the path on the way."""
        root = node
        while parent_of[root] != root:
            root = parent_of[root]
        # path compression: point every node on the path straight at the root
        while parent_of[node] != root:
            next_node = parent_of[node]
            parent_of[node] = root
            node = next_node
        return root
