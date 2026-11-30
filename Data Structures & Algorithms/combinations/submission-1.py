class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        out: List[List[int]] = []

        def backtracking(res: List[int], i: int) -> None:
            if i > n:
                if len(res) == k:
                    out.append(res.copy())
                return

            res.append(i)
            backtracking(res, i + 1)
            res.pop()
            backtracking(res, i + 1)


        backtracking([], 1)

        return out
        