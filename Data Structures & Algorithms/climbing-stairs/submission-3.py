class Solution:
    def climbStairs(self, n: int) -> int:
        prv_step, current_step = 1, 1

        for _ in range(n - 1):
            tmp = prv_step
            prv_step = prv_step + current_step
            current_step = tmp


        return prv_step

    
        