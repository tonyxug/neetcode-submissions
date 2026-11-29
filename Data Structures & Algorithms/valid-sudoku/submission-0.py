class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(9):
            if not self.isValid(board, row, row, 0, 8):
                return False
        for col in range(9):
            if not self.isValid(board, 0, 8, col, col):
                return False
        for row in range(0, 3):
            for col in range(0, 3):
                if not self.isValid(board, row * 3, row * 3 + 2, col * 3, col * 3 + 2):
                    return False
        return True

    def isValid(self, board: List[List[str]], rowLower: int, rowUpper: int, colLower: int, colUpper: int) -> bool:
        seen = set()
        for row in range(rowLower, rowUpper + 1):
            for col in range(colLower, colUpper + 1):
                if (board[row][col] != "."):
                    if board[row][col] in seen:
                        return False
                    else:
                        seen.add(board[row][col])
        return True
        