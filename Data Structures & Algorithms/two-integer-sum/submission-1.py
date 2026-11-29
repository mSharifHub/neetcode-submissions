class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        prev = {}

        for index, num in enumerate(nums):
            val = target - nums[index]
            if val not in prev:
                prev[num] = index
            else:
                return [prev.get(val), index]



