class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []

        def backtrack(opened: int, closed: int, curr: str) -> None:
            # No more to open
            if opened == n and closed == n:
                res.append(curr)
                return


            # add it to min delta?
            if opened > closed:
                curr += ")"
                backtrack(opened, closed + 1, curr)
                curr = curr[:-1] # reset curr

            # add it get opened closer to n
            if opened < n:
                curr += "("
                backtrack(opened + 1, closed, curr)

        backtrack(0, 0, "")
        return res
        