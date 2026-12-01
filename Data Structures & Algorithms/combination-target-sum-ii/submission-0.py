class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        # sort for numbers to be adjacent
        candidates.sort()

        result = []

        def dfs(idx,current,total):
            if total == target:
                result.append(current.copy())
                return

            if idx >= len(candidates) or total > target:
                return



            # we include 
            current.append(candidates[idx])
            dfs(idx +1, current, total + candidates[idx])

            # we exclude
            current.pop()

            while(idx  + 1 < len(candidates) and candidates[idx] == candidates[idx + 1]):
                idx += 1


            dfs(idx + 1, current, total)

        
        dfs(0,[],0)


        return result