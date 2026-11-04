class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        curr = {}
        i = 0
        max_freq = 0
        longest = 0

        for j in range(len(s)):
            curr[s[j]] = curr.get(s[j], 0) + 1
            max_freq = max(max_freq, curr[s[j]])

            while j - i + 1 - max_freq > k:
                curr[s[i]] -= 1
                i += 1

            longest = max(longest, j - i + 1)

        return longest