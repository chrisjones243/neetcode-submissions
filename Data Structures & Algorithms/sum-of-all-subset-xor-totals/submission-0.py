class Solution:
    def subsets(self, nums) -> List[List[int]]:

        out: List[List[int]] = []
        n: int = len(nums)

        def backTrack(i, subset):
            out.append(subset[:])

            for j in range(i, n):
                subset.append(nums[j])
                backTrack(j + 1, subset)
                subset.pop()

        backTrack(0, [])

        return out

    def subsetXORSum(self, nums: List[int]) -> int:

        subsets: List[List[int]] = self.subsets(nums)

        res: int = 0
        for subset in subsets:
            xorr = 0
            for num in subset:
                xorr ^= num
            res += xorr

        return res

        