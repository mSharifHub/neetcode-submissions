class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []

        def backtrack(current):
            if len(current) == len(nums):
                result.append(current.copy())
                return

            for num in nums:

                if num not in current:
                    # choosing the number
                    current.append(num)
                    # explore
                    backtrack(current)
                    #undue the choice
                    current.pop()


        backtrack([])
        return result