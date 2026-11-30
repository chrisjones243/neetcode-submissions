class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r: int, c: int, k: int) -> bool:
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return False
            if board[r][c] != word[k]:
                return False             # mismatch: dead path
            if k == len(word) - 1:
                return True              # matched the last letter

            tmp = board[r][c]
            board[r][c] = "#"
            
            # Explore across
            found: bool = ( 
                    dfs(r + 1, c, k + 1) or
                    dfs(r - 1, c, k + 1) or
                    dfs(r, c + 1, k + 1) or
                    dfs(r, c - 1, k + 1)
                )

            board[r][c] = tmp
            return found

        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True

        return False
