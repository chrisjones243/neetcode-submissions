class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        
        res: set[tuple[int, ...]] = set()

        def backtrack(left: List[int], curr: List[int]) -> None:
            if not left :
                res.add(tuple(curr))
                return

            for _ in range(len(left)):
                num = left.pop(0)
                curr.append(num)
                backtrack(left, curr)
                curr.pop()
                left.append(num)

        backtrack(nums, [])

        return [list(t) for t in res]