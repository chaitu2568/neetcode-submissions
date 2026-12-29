class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:

        res = []

        potions.sort()

        for i in range(len(spells)):

            count = 0

            low, high = 0,len(potions)-1

            while low <= high:

                mid = (low + high) // 2

                if potions[mid]*spells[i] >= success:
                    count += high-mid+1
                    high = mid -1
                else:
                    low = mid + 1
            
            res.append(count)
        
        return res
        