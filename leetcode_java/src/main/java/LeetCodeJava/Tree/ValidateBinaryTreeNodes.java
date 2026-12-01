package LeetCodeJava.Tree;

// https://leetcode.com/problems/validate-binary-tree-nodes/description/

import java.util.*;

/**
 * 1361. Validate Binary Tree Nodes
 * Medium
 *
 * You have n binary tree nodes numbered from 0 to n - 1 where node i has two children
 * leftChild[i] and rightChild[i], return true if and only if all the given nodes form
 * exactly one valid binary tree.
 *
 * If node i has no left child then leftChild[i] will equal -1, similarly for the right child.
 *
 * Note that the nodes have no values and that we only use the node numbers in this problem.
 *
 *
 * Example 1:
 *
 * Input: n = 4, leftChild = [1,-1,3,-1], rightChild = [2,-1,-1,-1]
 * Output: true
 *
 * Example 2:
 *
 * Input: n = 4, leftChild = [1,-1,3,-1], rightChild = [2,3,-1,-1]
 * Output: false
 *
 * Example 3:
 *
 * Input: n = 2, leftChild = [1,0], rightChild = [-1,-1]
 * Output: false
 *
 *
 * Constraints:
 *
 * n == leftChild.length == rightChild.length
 * 1 <= n <= 10^4
 * -1 <= leftChild[i], rightChild[i] <= n - 1
 *
 */
public class ValidateBinaryTreeNodes {

    // V0
    // IDEA: IN-DEGREE -> FIND THE ROOT -> BFS FROM ROOT, COUNT REACHED NODES
    //   a valid tree: every node has <= 1 parent, exactly one node has none (the root),
    //   and the root reaches all n nodes. The last check catches a separate cycle
    //   (1 -> 2 -> 1) sitting beside an otherwise valid tree.
    /**
     * time = O(N)
     * space = O(N)
     */
    public boolean validateBinaryTreeNodes(int n, int[] leftChild, int[] rightChild) {
        // inDegree[i] = how many nodes claim i as a child
        int[] inDegree = new int[n];
        for (int node = 0; node < n; node++) {
            int[] children = { leftChild[node], rightChild[node] };
            for (int child : children) {
                if (child == -1) {
                    continue;
                }
                inDegree[child]++;
                // a node with two parents can never be in a tree
                if (inDegree[child] > 1) {
                    return false;
                }
            }
        }

        // the root is the ONE node nobody points to
        int root = -1;
        for (int node = 0; node < n; node++) {
            if (inDegree[node] == 0) {
                // two parentless nodes = two separate trees
                if (root != -1) {
                    return false;
                }
                root = node;
            }
        }
        // every node has a parent -> the whole graph is one big cycle
        if (root == -1) {
            return false;
        }

        // BFS from the root: a tree reaches every node exactly once
        boolean[] visited = new boolean[n];
        visited[root] = true;
        int reached = 1;
        Deque<Integer> queue = new ArrayDeque<>();
        queue.offer(root);
        while (!queue.isEmpty()) {
            int node = queue.poll();
            int[] children = { leftChild[node], rightChild[node] };
            for (int child : children) {
                if (child == -1 || visited[child]) {
                    continue;
                }
                visited[child] = true;
                reached++;
                queue.offer(child);
            }
        }

        // fewer than n -> some nodes sit in a cycle the root cannot reach
        return reached == n;
    }

    // V1
    // IDEA: UNION FIND
    //   reject an edge whose child already has a parent (two parents) or whose ends are
    //   already connected (cycle); each accepted edge merges two components, and a tree
    //   ends with exactly one. Same check as LC 261 Graph Valid Tree.
    /**
     * time = O(N * alpha(N))
     * space = O(N)
     */
    public boolean validateBinaryTreeNodes_1(int n, int[] leftChild, int[] rightChild) {
        int[] parentOf = new int[n];          // union-find parent pointers
        for (int i = 0; i < n; i++) {
            parentOf[i] = i;
        }
        boolean[] hasParent = new boolean[n]; // tree parent already assigned?
        int components = n;

        for (int node = 0; node < n; node++) {
            int[] children = { leftChild[node], rightChild[node] };
            for (int child : children) {
                if (child == -1) {
                    continue;
                }
                // a node may be claimed as a child only once
                if (hasParent[child]) {
                    return false;
                }
                hasParent[child] = true;

                int rootA = find(parentOf, node);
                int rootB = find(parentOf, child);
                // already connected -> this edge closes a cycle
                if (rootA == rootB) {
                    return false;
                }
                parentOf[rootB] = rootA;
                components--;
            }
        }

        // a tree is exactly one connected component
        return components == 1;
    }

    /** Returns node's component root, compressing the path on the way. */
    private int find(int[] parentOf, int node) {
        int root = node;
        while (parentOf[root] != root) {
            root = parentOf[root];
        }
        // path compression: point every node on the path straight at the root
        while (parentOf[node] != root) {
            int next = parentOf[node];
            parentOf[node] = root;
            node = next;
        }
        return root;
    }
}
