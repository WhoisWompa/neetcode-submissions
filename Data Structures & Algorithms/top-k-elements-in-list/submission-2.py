class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = {}
        for i in nums:
            res[i] = res.get(i,0)+1

        arr = [[j,k] for k,j in res.items()]
        arr.sort(reverse=True)

        final = []
        while len(final)<k:
            final.append(arr[len(final)][1])

        return final