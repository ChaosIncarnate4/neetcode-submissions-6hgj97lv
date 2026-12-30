class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(9):
            colSet = set()
            for col in range(9):
                square = board[row][col]
                if square in colSet:
                    return False
                if square != '.':
                    colSet.add(square)
        
        for col in range(9):
            rowSet = set()
            for row in range(9):
                square = board[row][col]
                if square in rowSet:
                    return False
                if square != '.':
                    rowSet.add(square)

        for square in range(9):
            squareSet = set()
            for i in range(3):
                for j in range(3):
                    row = (square//3) * 3 + i
                    # 0 1 2, 3 4 5, 6 7 8
                    col = (square%3) * 3 + j
                    # 0 3 6, 1 4 7, 2 5 8
                    currSquare = board[row][col]
                    if currSquare in squareSet:
                        return False
                    if currSquare != '.':
                        squareSet.add(currSquare)

        return True