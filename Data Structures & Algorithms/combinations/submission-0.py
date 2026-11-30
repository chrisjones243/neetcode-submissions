class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        # list_n = list(range(1, n + 1))

        out: set[tuple[int]] = set()

        def backtracking(res: tuple[int], i: int) -> None:
            if len(res) == k:
                out.add(res)

            if i > n:
                return None

            backtracking(res, i + 1)
            res = list(res)
            res.append(i)
            res = tuple(res)
            backtracking(res, i + 1)


        backtracking([], 1)

        return [list(t) for t in list(out)]
        