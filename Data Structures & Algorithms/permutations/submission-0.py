class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        res: List[List[int]] = []

        def backtrack(left: List[int], curr: List[int]) -> None:
            if not left:
                res.append(curr.copy())
                return

            for _ in range(len(left)):
                num = left.pop(0)
                curr.append(num)
                backtrack(left, curr)
                left.append(num)
                curr.pop()

        backtrack(nums, [])

        return res

        