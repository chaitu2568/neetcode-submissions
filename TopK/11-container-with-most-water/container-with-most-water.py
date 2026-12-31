class Solution:
    def maxArea(self, height: list[int]) -> int:

        start, end = 0, len(height)-1

        maxi = 0

        while start < end:

            if height[start] < height[end]:
                maxi = max(maxi, height[start] * (end - start))
                start += 1
            else:
                maxi = max(maxi, height[end] * (end - start))
                end -= 1
        
        return maxi


        