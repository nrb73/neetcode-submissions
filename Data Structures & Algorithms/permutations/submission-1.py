class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        res = []
        subset = []
        used = set()


        def dfs():

            if len(subset) == len(nums):
                res.append(subset.copy())
                return

            for n in nums:
                if n in used:
                    continue
            
                subset.append(n)
                used.add(n)
                dfs()
                subset.pop()
                used.remove(n)

        dfs()
        return res
        