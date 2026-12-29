class Solution:
    def findPeakElement(self, nums: list[int]) -> int:

        if len(nums) == 1:
            return 0

        low,high = 0,len(nums)-1

        while low <= high:

            mid = (low + high)//2

            if low==high:
                return low
            
            if high==low+1:
                return low if nums[low]>nums[high] else high

            if nums[mid-1] <= nums[mid] and nums[mid] > nums[mid+1]:
                return mid

            elif nums[mid] <= nums[mid+1]:
                low = mid+1
            else:
                high = mid
        
        return low
        


        