class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_map = {}
        for num in nums:
            nums_map[num] = 1
        longest = 0
        for num in nums:
            if num - 1 not in nums_map:
                streak = 0
                while num in nums_map:
                    streak += 1
                    num += 1
                if streak > longest:
                    longest = streak
        return longest

        