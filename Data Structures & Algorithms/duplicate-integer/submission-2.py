class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        res = False

        for num in nums:
            if num in seen:
                res = True
                break
            seen.add(num)

        return res

        
        