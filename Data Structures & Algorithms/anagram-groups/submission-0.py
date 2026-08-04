class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        dics = defaultdict(list)

        for s in strs:
            alphaCode = self.getAlphaCode(s)
            dics[tuple(alphaCode)].append(s)
        
        res = []

        for key in dics:
            res.append(dics[key])
        return res

    
    def getAlphaCode(self, s):

        alpha = [0]*26

        for ch in s:
            alpha[ord(ch) - ord('a')] += 1
        
        return alpha

        


        