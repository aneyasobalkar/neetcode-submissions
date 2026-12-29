class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        #pattern: choose, explore, undo
        res = []
        path = []
        def dfs(i):
            #base case
            if i >= len(nums):
                res.append(path[:])
                return
            #explore by appending nums[i]
            path.append(nums[i])
            dfs(i+1)

            path.pop()
            #explore without it
            dfs(i+1)
            return 
        dfs(0)
        return res
