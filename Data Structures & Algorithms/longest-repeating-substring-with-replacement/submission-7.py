class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        curr = {}
        i = 0
        j = 1 
        curr[s[i]] = 1
        longest = 1
        while j < len(s):
            curr[s[j]] = curr.get(s[j], 0) + 1
            while j - i + 1 - max(curr.values()) > k:
                curr[s[i]] -= 1
                i += 1
            if j - i + 1 > longest:
                longest = j - i + 1
            j += 1
        return longest