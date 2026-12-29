class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        candidates.sort()
        def dfs(i, goal):
            if goal == 0:
                res.append(path[:])
                return
            if i == len(candidates) or goal < 0:
                return
            path.append(candidates[i])
            dfs(i+1, goal - candidates[i])
            path.pop()
            
            j = i
            while j < len(candidates) and candidates[j] == candidates[i]:
                j+=1
            dfs(j, goal)
        
        dfs(0, target)
        return res