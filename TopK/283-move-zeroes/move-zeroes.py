class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        curr = 0
        i = 0

        while i < len(nums):
            
            if nums[i] != 0:
                nums[curr],nums[i] = nums[i],nums[curr]
                curr += 1
            
            i += 1

        