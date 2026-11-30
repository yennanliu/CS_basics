"""

692. Top K Frequent Words
Medium

Given an array of strings words and an integer k, return the k most frequent strings.

Return the answer sorted by the frequency from highest to lowest. Sort the words with the same frequency by their lexicographical order.


Example 1:

Input: words = ["i","love","leetcode","i","love","coding"], k = 2
Output: ["i","love"]
Explanation: "i" and "love" are the two most frequent words.
Note that "i" comes before "love" due to a lower alphabetical order.
Example 2:

Input: words = ["the","day","is","sunny","the","the","the","sunny","is","is"], k = 4
Output: ["the","is","sunny","day"]
Explanation: "the", "is", "sunny" and "day" are the four most frequent words, with the number of occurrence being 4, 3, 2 and 1 respectively.
 

Constraints:

1 <= words.length <= 500
1 <= words[i] <= 10
words[i] consists of lowercase English letters.
k is in the range [1, The number of unique words[i]]
 

Follow-up: Could you solve it in O(n log(k)) time and O(n) extra space?

"""

# V0
# IDEA : COUNT + SORT BY (-FREQ, WORD)
#
#   Count every word, then sort the distinct words by a two-part key:
#   higher frequency first (so negate it), and on a tie the smaller word
#   first (plain string order). The first k words of that order are the answer.
#
#   e.g. words = ["i","love","leetcode","i","love","coding"], k = 2
#        counts = {i:2, love:2, leetcode:1, coding:1}
#        keys   = (-2,"i") < (-2,"love") < (-1,"coding") < (-1,"leetcode")
#        -> ["i","love"]
#
# time = O(n + m log m), space = O(m)   (n = len(words), m = distinct words)
from collections import Counter
import heapq
import random


class Solution(object):
    def topKFrequent(self, words, k):
        """
        :type words: List[str]
        :type k: int
        :rtype: List[str]
        """
        counts = Counter(words)
        candidates = list(counts.keys())

        # NOTE !!! negate the count so high frequency sorts first, while the
        #          word itself stays ascending for the lexicographic tie-break
        candidates.sort(key=lambda word: (-counts[word], word))
        return candidates[:k]


# V1
# IDEA : PRIORITY QUEUE (MIN-HEAP OF SIZE K)  -> answers the O(n log k) follow-up
#
#   Keep only the k BEST words seen so far in a min-heap whose top is the
#   WORST of them. Push each word; once the heap holds k + 1, pop the top —
#   it cannot be in the answer, because k words already beat it.
#
#   "Worst" has to be defined on both parts of the order:
#     - lower frequency is worse;
#     - on a tie, the lexicographically LARGER word is worse.
#   A tuple (freq, word) gets the tie backwards (it pops the smaller word),
#   so each entry is wrapped in WordFreq, whose __lt__ spells the order out.
#
#   The heap pops worst -> best, so the k survivors are reversed at the end.
#
#   e.g. counts = {the:4, is:3, sunny:2, day:1}, k = 2
#        push the, is        -> heap [is, the]
#        push sunny -> pop sunny ; push day -> pop day
#        pop order: is, the  -> reversed -> ["the","is"]
#
# time = O(n + m log k), space = O(m)   (the heap itself holds k + 1)


class WordFreq(object):
    """Heap entry: a word with its count, ordered so the WORST candidate is smallest."""

    def __init__(self, word, freq):
        self.word = word
        self.freq = freq

    def __lt__(self, other):
        # lower frequency = worse = popped first
        if self.freq != other.freq:
            return self.freq < other.freq
        # NOTE !!! same frequency: the lexicographically LARGER word is worse,
        #          so it must compare as "smaller" and leave the heap first
        return self.word > other.word


class Solution2(object):
    def topKFrequent(self, words, k):
        """
        :type words: List[str]
        :type k: int
        :rtype: List[str]
        """
        counts = Counter(words)

        # min-heap holding the best k words seen so far; heap[0] is the worst of them
        heap = []
        for word, freq in counts.items():
            heapq.heappush(heap, WordFreq(word, freq))
            # more than k candidates -> the worst one can never make the top k
            if len(heap) > k:
                heapq.heappop(heap)

        # pops come out worst -> best; collect, then reverse to best -> worst
        result = []
        while heap:
            result.append(heapq.heappop(heap).word)
        result.reverse()
        return result


# V1-1
# IDEA : PRIORITY QUEUE (HEAPIFY ALL, POP K)
#
#   Put every distinct word in a heap keyed by (-freq, word): the smallest
#   tuple is the most frequent word, ties broken by the smaller word — exactly
#   the answer order, so no wrapper class is needed. heapify is O(m), then pop k.
#
#   Simpler to write than V1, but the heap holds all m words, so it does not
#   meet the O(n log k) follow-up; V1 does.
#
# time = O(n + m + k log m), space = O(m)


class Solution3(object):
    def topKFrequent(self, words, k):
        """
        :type words: List[str]
        :type k: int
        :rtype: List[str]
        """
        counts = Counter(words)

        heap = []
        for word, freq in counts.items():
            heap.append((-freq, word))
        heapq.heapify(heap)                 # O(m), cheaper than m pushes

        result = []
        for _ in range(k):
            neg_freq, word = heapq.heappop(heap)
            result.append(word)
        return result


# V2
# IDEA : BUCKET SORT BY FREQUENCY
#
#   A frequency is between 1 and n, so bucket[f] = the words seen exactly f
#   times. Walk the buckets from n down to 1, sorting each bucket (the
#   lexicographic tie-break lives inside one bucket), until k words are taken.
#
# time = O(n + m log m) worst case (one bucket holding every word),
#        O(n) when the buckets are small; space = O(n)


class Solution4(object):
    def topKFrequent(self, words, k):
        """
        :type words: List[str]
        :type k: int
        :rtype: List[str]
        """
        counts = Counter(words)

        # buckets[f] = every word that appears exactly f times
        buckets = [[] for _ in range(len(words) + 1)]
        for word, freq in counts.items():
            buckets[freq].append(word)

        result = []
        for freq in range(len(words), 0, -1):
            # same frequency -> lexicographic order decides
            for word in sorted(buckets[freq]):
                result.append(word)
                if len(result) == k:
                    return result
        return result


# V3
# IDEA : QUICKSELECT ON (-FREQ, WORD), THEN SORT THE FIRST K
#
#   Partition the (-freq, word) pairs so the k smallest (= the k best) sit in
#   positions 0..k-1, in any order, then sort only those k.
#
# NOTE : O(m) on average but easy to get wrong live — learn V0 / V1 first
#
# time = O(n + m + k log k) on average, O(m^2) worst case; space = O(m)


class Solution5(object):
    def topKFrequent(self, words, k):
        """
        :type words: List[str]
        :type k: int
        :rtype: List[str]
        """
        counts = Counter(words)
        pairs = []
        for word, freq in counts.items():
            pairs.append((-freq, word))

        self.select_k_smallest(pairs, k)

        best = sorted(pairs[:k])
        result = []
        for neg_freq, word in best:
            result.append(word)
        return result

    def select_k_smallest(self, items, k):
        """Rearrange items in place so items[:k] are its k smallest (unordered)."""
        left, right = 0, len(items) - 1
        while left <= right:
            pivot_idx = self.partition(items, left, right, random.randint(left, right))
            if pivot_idx == k - 1:
                return
            if pivot_idx > k - 1:
                right = pivot_idx - 1       # the k-th smallest is left of the pivot
            else:
                left = pivot_idx + 1        # it is right of the pivot

    def partition(self, items, left, right, pivot_idx):
        """Lomuto partition of items[left..right]; returns the pivot's final index."""
        pivot = items[pivot_idx]
        # park the pivot at the end while scanning
        items[pivot_idx], items[right] = items[right], items[pivot_idx]

        # items[left..store-1] are all < pivot
        store = left
        for i in range(left, right):
            if items[i] < pivot:
                items[i], items[store] = items[store], items[i]
                store += 1

        # drop the pivot between the two halves
        items[right], items[store] = items[store], items[right]
        return store
