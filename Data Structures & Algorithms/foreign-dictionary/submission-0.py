class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        indegree = {ch : 0 for word in words for ch in word}
        graph = defaultdict(list)

        #WORDS are already in lexicographically sorted order

        for i in range(len(words)-1):

            first, second = words[i],words[i+1]
            
            for j in range(min(len(first),len(second))):

                if first[j] != second[j]:
                    graph[first[j]].append(second[j])
                    indegree[second[j]] += 1
                    break

                # failed prefix constraint to maintain order ex: wrf, wrft right order but wrft, wrf
                mini = min(len(first),len(second))
                if j == mini - 1 and len(second) < len(first):
                    return ""
        
        queue = deque()

        for ch in indegree:

            if indegree[ch] == 0:
                queue.append(ch)
        
        res = ""

        while queue:

            node = queue.popleft()
            res += node

            for nei in graph[node]:

                indegree[nei] -= 1

                if indegree[nei] == 0:
                    queue.append(nei)
        
        # if all the chars in all the given words are not in result, then res is not valid

        if len(res) != len(indegree):
            return ""

        return res
        