class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        left, i, right = 0,0,len(nums)-1

        # WHEN PASSER i MEETS RIGHT, BY THAT TIME LEFT OF PASSER
        # ARE ALREADY SORTED AND RIGHT OF PASSER WHICH IS RIGHT AND ALREADY FILLED WITH 2'S
        while i <= right:

            if nums[i] == 0:
                nums[left],nums[i] = nums[i],nums[left]
                left += 1
                i += 1
            
            elif nums[i] == 2:
                nums[right],nums[i] = nums[i],nums[right]
                right -= 1
            
            else:
                i += 1
        