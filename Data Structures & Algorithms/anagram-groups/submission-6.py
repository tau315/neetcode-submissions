class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for ana in strs:
            encoding = [0] * 26
            for ch in ana:
                encoding[ord(ch) - ord('a')] += 1
            cur_anas = anagrams.get(tuple(encoding), [])
            cur_anas.append(ana)
            anagrams[tuple(encoding)] = cur_anas
        ans = []
        for k, v in anagrams.items():
            ans.append(v)
        return ans
         
                
            
            
        