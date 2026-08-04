class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        dics = Counter(nums)

        pq = []

        for num in dics:
            heapq.heappush(pq,(-dics[num],num))
        
        res = []

        while k > 0:
            res.append(heapq.heappop(pq)[1])
            k -= 1
        
        return res

        
        