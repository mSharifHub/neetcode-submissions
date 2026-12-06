class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        res  = []

        def backtrack(start,subset):
            res.append(subset.copy())

            for idx in range(start,len(nums)):
                if idx > start and nums[idx] == nums[idx -1]:
                    continue
                # choosing
                subset.append(nums[idx])
                # explore
                backtrack(idx + 1, subset)
                # not inclugin
                subset.pop()


        backtrack(0,[])

        return res

                    
        