class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:

        #we can solve it by monotonically increasing stack
        stack = []
        maxi = 0

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                index,height = stack.pop()
                maxi = max(maxi,height * (i - index))
                start = index
            stack.append((start,h))
        
        #remaining elements in stack to reach until the end of histogram for the area
        while stack:
            index,height = stack.pop()
            maxi = max(maxi, height * (len(heights)-index))
        
        return maxi
        

        





        