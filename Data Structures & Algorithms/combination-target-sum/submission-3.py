class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        res = []

        def dfs(idx, current, total):

            if total == target:
                res.append(current.copy())
                return

            if idx >= len(nums) or total > target:
                return
            
            #include the candidate    
            current.append(nums[idx])
            dfs(idx,current,total + nums[idx])

            #exclude the candiate
            current.pop()
            dfs(idx + 1, current, total)

        

        dfs(0,[],0)
        
        return res


        