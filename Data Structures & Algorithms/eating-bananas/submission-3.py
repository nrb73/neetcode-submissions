class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        l, r = 1, max(piles)
        k = -1

        def calcHours(piles, k):
            total = 0
            for p in piles:
                total += math.ceil(p / k)
            return total
                    


        while (l <= r):

            mid = (l + r) // 2
            totalHours = calcHours(piles, mid)

            if (totalHours > h):
                l = mid + 1
            else:
                k = mid
                r = mid - 1
            
        return k

        






        