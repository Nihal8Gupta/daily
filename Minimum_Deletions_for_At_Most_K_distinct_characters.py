from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        print(freq)
        sort_freq = sorted(freq.values(), reverse=True)
        return sum(sort_freq[k:])

print(Solution().minDeletion("aabb", 2))