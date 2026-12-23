class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:

        # find next greater element (the next day with warmer tempearture)

        # maintain monotonically decreasing stack -> which basically contains the elements where warmer temperature is not found yet (that means everthing is smaller compared to previous which builds decreasing stack)
        n = len(temperatures)
        res = [0]*n
        stack = []

        for i in range(n):

            #found next first warmer temperature for current elem
            while stack and temperatures[stack[-1]] < temperatures[i]:
                ind = stack.pop()
                res[ind] = i - ind
            
            stack.append(i)
        
        return res


        