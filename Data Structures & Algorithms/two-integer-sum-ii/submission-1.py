class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        if len(numbers) < 2:
            return []

        left = 0
        right = len(numbers) - 1
        res = []

        while left < right:
            sum_val = numbers[left] + numbers[right]

            if sum_val  == target:
                res = [left + 1 ,right + 1]
                break

            elif sum_val > target:
                right -= 1

            else:
                left +=1
        
        return res

        

            

        