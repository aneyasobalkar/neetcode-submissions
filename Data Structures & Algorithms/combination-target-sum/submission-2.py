class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        #choose, explore, undo
        res = []
        path = []
        def dfs(i):
            pathsum = sum(path)
            if pathsum == target:
                res.append(path[:])
                return
            if i == len(nums) or pathsum > target:
                return
            path.append(nums[i])
            dfs(i)
            path.pop()
            dfs(i+1)
        dfs(0)
        return res