class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res: set[tuple[int, ...]] = set()

        n = len(nums)

        def backtrack(i: int, curr: List[int]) -> None:
            if i == n:
                res.add(tuple(curr))
                return None

            curr.append(nums[i])
            backtrack(i + 1, curr)
            curr.pop()
            backtrack(i + 1, curr)

        backtrack(0, [])

        return [list(t) for t in res]