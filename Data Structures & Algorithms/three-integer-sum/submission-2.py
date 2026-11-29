class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()

        seen = set()
        res = []

        for idx, num in enumerate(nums):
            if num > 0:
                break
                
            if idx > 0 and num in seen:
                continue

            seen.add(num)

            left = idx + 1
            right = len(nums) - 1

            while left < right:
                threeSum =  num + nums[left] + nums[right]
                if threeSum > 0:
                    right -= 1
                elif threeSum  < 0:
                    left += 1

                else:
                    res.append([num,nums[left], nums[right]])
                    left += 1
                    right -=1
                    while left < right and nums[left] == nums[left - 1]:
                        left +=1

        return res

        