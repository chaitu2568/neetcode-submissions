class Solution:
    def minEatingSpeed(self, apples: list[int], h: int) -> int:
        
        # array of apples picked at rate (inspired form hello interview)
        start,end = 1,max(apples)

        while start < end:

            mid = (start + end) // 2

            time = 0
            for apple in apples:
                time += (apple + mid - 1) // mid
            
            # too slow rate at mid
            if time > h:
                start = mid + 1
            else:
                # if time <= h, end could be min rate or going more than that doesn't help to find min rate either...
                end = mid
        
        return start
        