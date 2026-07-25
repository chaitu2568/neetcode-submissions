class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        indegree = {i:0 for i in range(numCourses)}

        graph = defaultdict(list)

        for pair in prerequisites:
            graph[pair[1]].append(pair[0])
        
        for node in graph:

            for neighbour in graph[node]:
                
                # because for all these neighbors, node is dependent
                indegree[neighbour] += 1

        queue = deque()

        for node in indegree:
            if indegree[node] == 0:
                queue.append(node)
        
        res = []
        while queue:
            node = queue.popleft()
            res.append(node)

            for nei in graph[node]:
                indegree[nei] -= 1
                #which means there are no dependent courses
                if indegree[nei] == 0:
                    queue.append(nei)
        
        if len(res) == numCourses:
            return res
        
        return []
        