class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        col = [[] for n in range(9)]
        square = [[] for n in range(9)]
        for n in range(9):
            for m in range(len(board[n])):
                col[m].append(board[n][m])
                square[(m//3) * 3 + (n//3)].append(board[n][m])
        for c in col:
            c = [x for x in c if x != '.']
            if len(c) != len(set(c)):
                return False
        for s in square:
            s = [x for x in s if x != '.']
            if len(s) != len(set(s)):
                return False
        for n in range(9):
            board[n] = [x for x in board[n] if x != '.']
            if len(board[n]) != len(set(board[n])):
                return False
        return True
