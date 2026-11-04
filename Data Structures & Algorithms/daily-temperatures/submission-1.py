class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        ans = [0] * len(temperatures)
        i = 0
        for temp in temperatures:
            while stack and temperatures[stack[-1]] < temp:
                index = stack.pop()
                ans[index] = i - index
            stack.append(i)
            i += 1
        return ans