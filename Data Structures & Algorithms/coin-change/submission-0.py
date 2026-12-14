class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {} # already visited

        def dfs(a): # minimum amount of coinst to make a
            if a == 0: # we need 0 coins to make 0
                return 0

            if a in memo: # we already visited
                return memo[a]

            result = float("inf") # unknown value 

            for coin in coins: # we will try each coin at time
                if a - coin >= 0:
                    result = min(result, 1 + dfs(a - coin))


            memo[a]= result
            return result


        result = dfs(amount)

        return result if result !=float('inf') else -1



        