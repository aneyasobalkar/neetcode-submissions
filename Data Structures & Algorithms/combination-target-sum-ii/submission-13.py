class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = set()
        path = []
        candidates.sort()
        def dfs(i):
            path_sum = sum(path)
            if path_sum == target:
                res.add(tuple(path))
            if i == len(candidates) or path_sum > target:
                return
            path.append(candidates[i])
            dfs(i+1)
            path.pop()
            j = i
            while j < len(candidates) and candidates[j] == candidates[i]:
                j+=1
            dfs(j)
        
        dfs(0)
        return [list(i) for i in list(res)]