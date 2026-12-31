class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        nums1 = list(word1)
        nums2 = list(word2)

        res = []

        i, j = 0,0

        while i < len(nums1) and j < len(nums2):
            res.append(nums1[i])
            res.append(nums2[j])
            i += 1
            j += 1
        
        if i < len(nums1):
            res.extend(nums1[i:])
        
        if j < len(nums2):
            res.extend(nums2[j:])
        
        return "".join(res)
        